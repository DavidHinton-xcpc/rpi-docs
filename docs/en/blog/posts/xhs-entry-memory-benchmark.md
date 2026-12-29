---
date: '2026-12-28'
description: 'A Xiaohongshu visual post on entry memory: the same shop_tdd bug-fix task, cgroup v2 sampling, and why WorkrPi desktop uses 2.7x less anonymous heap than OpenCode Rune.'
tags: [rpi, WorkrPi, benchmark, memory, Rust]
cover: /images/blog/bench/xhs-01.png
---

# Same Rust desktop rewrite, 2.7x less agent heap

This is the English companion to the [Chinese Xiaohongshu post](/blog/posts/xhs-entry-memory-benchmark). The complete 17-slide visual package (1080×1440 PNGs, no-QR HTML sources, generator script, PDF and contact sheet) is bundled in the `xhs-entry-memory-benchmark` materials (see `/blog/materials/`).

> Data snapshot: `github.com/DavidHinton-xcpc/rpi-benchmarks` (2026-12-25). For methodology and interpretation boundaries, see [Entry memory benchmark methodology](/en/rpi/entry-memory-benchmark).

## Headline

Same Rust desktop rewrite, 2.7x less agent heap ⚡

## Post body

On the same bug-fix task (`shop_tdd`, 5 pytest checks green, independently verified), two "Rust desktop rewrites" ran 3 rounds each; the table shows the median:

- **WorkrPi Desktop (GPUI)**: peak RSS 414.0 MiB, anonymous heap 121.1 MiB
- **OpenCode Rune**: peak RSS 629.6 MiB, anonymous heap 329.4 MiB

The gap is not in the GUI, it is in the agent runtime. Rune removed Electron / Chromium, and its GUI itself is only ~230 MiB; but the agent still runs on Bun via `opencode-cli serve --service` (340–522 MiB), with 707.8 MiB idle RSS. WorkrPi builds both the GUI and the agent runtime natively in Rust: a single binary, no JS engine, session-on-demand fork, one shared host across sessions (33% less with 4 sessions), and `.so` plugins.

The full nine-entry leaderboard: rpi TUI 40.5, rpi CLI -p 56.5, rpi RPC 73.0, WorkrPi headless 99.5, rpi web 101.2, pi 1.11 137.0, WorkrPi desktop 414.0, opencode CLI 605.8, OpenCode Rune 629.6 MiB.

## Links

- Full report: https://davidhinton-xcpc.github.io/pi-rust/rpi-perf-2026-12/
- Data and raw JSON: https://github.com/DavidHinton-xcpc/rpi-benchmarks
- Try three official UIs online: https://davidhinton-xcpc.github.io/rpi-ui-demo/
- Website: https://rpi.bigfisharc.cn/
- Project repository: https://github.com/bigfish1913/pi-rust
- WorkrPi desktop: https://github.com/pi-rust/rpi-work

## Contact sheet

![17-slide contact sheet](/images/blog/bench/xhs-contact-sheet.png)

*Overview of all 17 slides; individual PNGs, HTML sources, assets and PDF are in the materials package.*

## Materials package

| Path | Description |
| --- | --- |
| `article.md` | rpi project introduction manuscript used as source context |
| `caption.md` | Xiaohongshu title, short body, direct links and hashtags |
| `build-noqr.py` | Generator script for the no-QR edition |
| `slides-noqr/01.html`–`17.html` | HTML slide sources |
| `images/01.png`–`17.png` | 17 final slide images |
| `images/00-contact-sheet.png` | Contact sheet |
| `assets/` | Logo, diagrams, UI screenshots and other offline assets |
| `rpi-benchmark-xhs-2026-12-noqr.pdf` | 17-page PDF edition |
| `README.md` | Package overview and reproduction instructions |
