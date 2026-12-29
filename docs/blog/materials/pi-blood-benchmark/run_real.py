#!/usr/bin/env python3
"""Real-model comparison on Xing4.1-Preview for pi, pi-blood, rpi.
Same model config + api key as ~/.rpi/agent/models.json. pi-blood needs a local HTTP->HTTPS
relay because Blood's TLS stack only speaks TLS 1.3 and the TeleAI endpoint rejects TLS 1.3."""
import json, os, random, re, shutil, statistics, subprocess, sys, tempfile, time

BASE = '/home/xiachen/pi-blood-bench'
SIDES = {
    'pi': dict(bin=BASE+'/pi-npm/node_modules/.bin/pi', conf='.pi/agent', env_path=BASE+'/node22/bin:'+os.environ['PATH']),
    'pi-blood': dict(bin=BASE+'/bin/pi-blood/pi-blood', conf='.pi-blood', env_path=os.environ['PATH']),
    'rpi': dict(bin=BASE+'/bin/rpi/rpi', conf='.rpi/agent', env_path=os.environ['PATH']),
}
HOME_ROOT = '/home/xiachen/pi-blood-bench/real/homes'
for n, s in SIDES.items():
    h = os.path.join(HOME_ROOT, n)
    conf = os.path.join(h, s['conf'])
    os.makedirs(conf, exist_ok=True); os.makedirs(h+'/tmp', exist_ok=True)
    rpi_models = json.load(open(os.path.expanduser('~/.rpi/agent/models.json')))
    prov = dict(rpi_models['providers']['teleai'])
    # For pi-blood only, point baseUrl at the local HTTP relay (same API/key/model).
    if n == 'pi-blood':
        prov['baseUrl'] = 'http://127.0.0.1:18445'
    json.dump({'providers': {'teleai': prov}}, open(conf+'/models.json', 'w'))
    settings = {'quietStartup': True, 'defaultProvider': 'teleai', 'defaultModel': 'Xing4.1-Preview',
                'defaultThinkingLevel': 'medium'}
    if n == 'pi-blood':
        settings['defaultTools'] = ['read', 'bash', 'edit', 'write']
    json.dump(settings, open(conf+'/settings.json', 'w'))

def env(n):
    s = SIDES[n]
    return {'PATH': s['env_path'], 'HOME': os.path.join(HOME_ROOT, n), 'TMPDIR': os.path.join(HOME_ROOT, n, 'tmp'),
            'PI_OFFLINE': '1', 'RPI_OFFLINE': '1', 'TERM': 'xterm-256color', 'COLORTERM': 'truecolor',
            'LANG': 'en_US.UTF-8', 'SHELL': '/bin/bash'}

def run(n, args, cwd, timeout=120):
    began = time.monotonic()
    try:
        p = subprocess.run([SIDES[n]['bin'], '--provider', 'teleai', '--model', 'Xing4.1-Preview', '--thinking', 'medium', *args],
                           cwd=cwd, env=env(n), capture_output=True, text=True, timeout=timeout, stdin=subprocess.DEVNULL)
        out = p.stdout + p.stderr
        rc = p.returncode
    except subprocess.TimeoutExpired as e:
        out = (e.stdout or b'').decode() + (e.stderr or b'').decode() if isinstance(e.stdout, bytes) else str(e.stdout)+str(e.stderr)
        rc = 124
    return {'ms': (time.monotonic()-began)*1000, 'rc': rc, 'out': out[-2000:]}

# Task definitions: each returns (ok, detail)
def task_reply(n, cwd):
    r = run(n, ['--no-session', '-p', 'Reply with exactly the word OK and nothing else.'], cwd)
    ok = r['rc'] == 0 and 'ok' in r['out'].lower()
    return r, ok, r['out'].strip()[-80:]

def task_tool(n, cwd):
    # one bash command via agent
    open(cwd+'/nums.txt', 'w').write('\n'.join(str(i) for i in range(1, 11)) + '\n')
    prompt = ('Use the bash tool to run: awk \'{s+=$1} END {print s}\' nums.txt . '
              'Then reply with only the resulting number.')
    r = run(n, ['--no-session', '-p', prompt], cwd)
    ok = r['rc'] == 0 and re.search(r'\b55\b', r['out']) is not None
    return r, ok, r['out'].strip()[-120:]

def task_edit(n, cwd):
    path = cwd + '/bug.py'
    open(path, 'w').write('def add(a, b):\n    return a - b\n\nif __name__ == "__main__":\n    assert add(2, 3) == 5\n    print("PASS")\n')
    prompt = ('Fix the bug in bug.py so that running `python3 bug.py` prints PASS. '
              'Use the edit tool, then verify by running it.')
    r = run(n, ['--no-session', '-p', prompt], cwd)
    ok = r['rc'] == 0
    try:
        chk = subprocess.run(['python3', 'bug.py'], cwd=cwd, capture_output=True, text=True, timeout=10)
        ok = ok and chk.returncode == 0 and 'PASS' in chk.stdout
    except Exception:
        ok = False
    src = open(path).read() if os.path.exists(path) else ''
    return r, ok, origin_summary(r['out'])

def origin_summary(out):
    return out.strip()[-120:]

TASKS = {'reply': task_reply, 'tool': task_tool, 'edit': task_edit}
ROUNDS = int(sys.argv[1]) if len(sys.argv) > 1 else 3
outfile = sys.argv[2] if len(sys.argv) > 2 else BASE + '/real/raw_real.json'
results = {t: {n: [] for n in SIDES} for t in TASKS}
fails = {t: {} for t in TASKS}
for t, fn in TASKS.items():
    for rnd in range(ROUNDS):
        order = list(SIDES); random.shuffle(order)
        for n in order:
            if n in fails[t]: continue
            work = tempfile.mkdtemp(prefix=f'real-{t}-{n}-')
            try:
                r, ok, detail = fn(n, work)
                r['ok'] = ok; r['detail'] = detail; r['round'] = rnd
                results[t][n].append(r)
                print(f"{t} r{rnd} {n:9s} ok={ok} ms={r['ms']:.0f} rc={r['rc']} {detail[:60]!r}", flush=True)
            except Exception as e:
                fails[t][n] = str(e); print(t, n, 'FAIL', e, flush=True)
            finally:
                shutil.rmtree(work, ignore_errors=True)
    json.dump({'results': results, 'fails': fails}, open(outfile, 'w'), indent=1)
json.dump({'results': results, 'fails': fails}, open(outfile, 'w'), indent=1)
print('wrote', outfile)
