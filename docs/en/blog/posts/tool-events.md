---
date: '2026-12-27'
description: Run the same prompt twice with an offline provider. Only one run calls a tool. Which events should an integration test check?
tags: [rpi, Extensions, Testing]
cover: /images/blog/tool-events.svg
---

# The Agent returned completed. Did the tool run?

Suppose you wrote a text length tool for rpi. After each change, a test starts an Agent, sends a prompt and checks the outcome. Today you left out the argument that loads your extension. The test still passed.

You can reproduce this in two local runs. Look at the status at the start of the first two lines.

```text
completed calls=0 Demo ready
completed calls=1 bytes=10, scalars=6, lines=1
text_stats isError=False {'bytes': 10, 'scalars': 6, 'lines': 1}
```

Both runs finished normally. Only the second one counted the text.

## Change just the availability of the tool

The experiment uses `docs-demo`, an offline provider in the documentation repository. A few lines of [Rust](https://github.com/pi-rust/rpi-docs/blob/main/examples/rpi-demo-provider/src/lib.rs) determine its behavior. On a user message it checks the tool list. If `text_stats` is missing, it replies `Demo ready`. If the tool is present, the provider asks it to count `你好 rpi`, then returns the tool’s text as its final reply.

Both processes receive the prompt `demo`. Neither needs a model API key. The first run loads only the provider. The second also loads the tool extension and adds `text_stats` to the available tools. Each runs in a separate temporary directory.

You’ll need Python 3, Rust 1.89 or later and a native build toolchain. Run these commands at the root of the [documentation repository](https://github.com/pi-rust/rpi-docs). Cargo may need network access for the first build.

```sh
rpi --version
python3 examples/compare_tool_runs.py
```

On macOS ARM64, rpi 1.4.0 and 1.5.0 both produced the output above. The [comparison script](https://github.com/pi-rust/rpi-docs/blob/main/examples/compare_tool_runs.py) shows which fields each run captures.

## Why use 你好 rpi?

With `hello`, an implementation that counts UTF-8 bytes for both lengths would pass. In `你好 rpi`, each Chinese character takes three bytes. The space and the three ASCII letters take one byte each. That makes **10 bytes, 6 Unicode scalar values and 1 line**.

This tiny example lets us check two things at once. Did the call happen? Did the tool count the two lengths correctly?

## Give the test a reason to fail

In the `--mode json` event stream, `result.outcome` tells you how the run ended. Check `tool_execution_end` for evidence that the tool did the expected work. With a provider scripted to request exactly one call, the assertions are straightforward.

```python
calls = [e for e in events if e["type"] == "tool_execution_end"]
assert len(calls) == 1
call = calls[0]
assert call["toolName"] == "text_stats"
assert call["isError"] is False
assert call["result"]["details"] == {"bytes": 10, "scalars": 6, "lines": 1}
assert events[-1]["type"] == "result"
assert events[-1]["outcome"] == "completed"
```

Feed this test the first run’s events and it stops at `len(calls) == 1`. That’s the failure we wanted. The complete check in the repository also verifies the final reply. Run it with the following command.

```sh
python3 examples/check_extension.py
```

For a file-writing tool, I’d also read the file back from the temporary directory and check its path and contents. The event tells you what result the host received. Reading the file confirms that the next step can use it.

Continue with the [rpi run lifecycle](/en/rpi/lifecycle#wire) and [your first Rust tool extension](/en/extensions/first-tool#run).
