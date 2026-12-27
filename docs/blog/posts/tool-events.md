---
date: '2026-12-27'
description: 同一条提示跑两遍，一次调用工具，一次没有。用离线 Provider 做个对照实验，看看自动化测试应该检查哪些事件。
tags: [rpi, 扩展, 测试]
cover: /images/blog/tool-events.svg
---

# Agent 返回了 completed，工具真的跑了吗？

假设你给 rpi 写了一个统计文本长度的工具。每次修改扩展后，测试脚本都会启动一次 Agent，发一条消息，然后检查运行结果。今天你漏掉了加载工具的参数，测试却还是绿的。

这个问题可以用两次本地运行复现。先看输出，注意每行开头的状态。

```text
completed calls=0 Demo ready
completed calls=1 bytes=10, scalars=6, lines=1
text_stats isError=False {'bytes': 10, 'scalars': 6, 'lines': 1}
```

两次都正常结束。第二次才真正统计了文本。

## 只改变工具是否可用

这次用文档仓库里的 `docs-demo` 代替在线模型。它的行为由几行 [Rust 代码](https://github.com/pi-rust/rpi-docs/blob/main/examples/rpi-demo-provider/src/lib.rs) 决定。收到用户消息时，它会先看工具列表。如果看不到 `text_stats`，就回复 `Demo ready`。如果看到了，就要求工具统计 `你好 rpi`，再把工具返回的文本作为最终答复。

这样，两个进程都收到相同的提示 `demo`，也都不需要模型密钥。第一轮只加载 Provider，第二轮额外加载工具扩展并把 `text_stats` 放进可用工具列表。整个实验在两份独立的临时目录中运行。

准备好 Python 3、Rust 1.89 或更高版本和本机编译工具链。在[文档仓库](https://github.com/pi-rust/rpi-docs)根目录执行以下命令。首次编译可能需要联网下载 Cargo 依赖。

```sh
rpi --version
python3 examples/compare_tool_runs.py
```

在 macOS ARM64 上，rpi 1.4.0 和 1.5.0 都给出了开头的结果。你可以打开[对照脚本](https://github.com/pi-rust/rpi-docs/blob/main/examples/compare_tool_runs.py)，看看每次运行收集了哪些字段。

## 为什么选「你好 rpi」

如果输入只有 `hello`，把 UTF-8 字节数当作字符数的错误实现也能过关。换成 `你好 rpi`，两个汉字各占 3 个字节，空格和三个英文字母各占 1 个字节。合计 **10 个字节、6 个 Unicode 标量值、1 行**。

这个小例子一次就能检验两件事。工具调用是否真正发生，以及工具是否把两种长度算对了。

## 给测试加上能失败的条件

在 `--mode json` 的事件流里，`result.outcome` 回答的是整次运行如何结束。要证明工具完成了预期工作，还需要检查 `tool_execution_end`。对这个确定只调用一次工具的例子，可以这样写：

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

现在，把第一轮的事件交给这段测试，它会停在 `len(calls) == 1`。这正是我们想看到的失败。仓库里的完整检查还会核对最终答复，可以直接运行：

```sh
python3 examples/check_extension.py
```

换成写文件的工具，我还会在临时目录里读回文件，检查路径和内容。工具事件能告诉你宿主收到了什么结果，读回文件才能确认下一步要使用的数据已经落盘。

继续阅读 [rpi 运行生命周期](/rpi/lifecycle#wire) 和 [从零编写第一个 Rust 工具扩展](/extensions/first-tool#run)。
