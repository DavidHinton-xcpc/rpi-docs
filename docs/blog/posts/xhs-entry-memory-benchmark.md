---
date: '2026-12-28'
description: 用同一道真实修 Bug 任务和 cgroup v2 采样，对比 WorkrPi 桌面端、OpenCode Rune 等九个入口的峰值 RSS 与真堆占用，并解释底层运行时差异。
tags: [rpi, WorkrPi, 性能测试, 内存, Rust]
cover: /images/blog/bench/xhs-01.png
---

# 同为 Rust 重写桌面端，Agent 真堆内存差 2.7 倍

这是一篇发布在小红书的图文分享的完整 Markdown 版本。文字版正文如下，17 张 1080×1440 图、无二维码 HTML 幻灯片、生成脚本、PDF 和总览图保存在`xhs-entry-memory-benchmark` 素材包（见 `/blog/materials/`）中，可按 `README.md` 重新渲染。

> 中文版本对应 [English edition](/en/blog/posts/xhs-entry-memory-benchmark)。本次数据快照来自 `github.com/DavidHinton-xcpc/rpi-benchmarks`（2026-12-25）。

## 标题

同为 Rust 重写桌面端，Agent 真堆内存差 2.7 倍 ⚡

## 正文

同一道修 Bug 题（shop_tdd，5 个 pytest 全绿、外部独立验收），两个「Rust 重写桌面端」跑 3 轮取中位数：

- **WorkRPi 桌面（GPUI）**：峰值 RSS 414.0 MiB，真堆 Anon 121.1 MiB
- **OpenCode Rune**：峰值 RSS 629.6 MiB，真堆 Anon 329.4 MiB

差距不在 GUI，在 Agent 运行时。Rune 去掉了 Electron / Chromium，GUI 本体确实只有 ~230 MiB；但 Agent 仍跑在 Bun 的 `opencode-cli serve --service`（340–522 MiB），空载 RSS 707.8 MiB。WorkRPi 把 GUI 和 Agent 运行时都做成 Rust 原生：单二进制、无 JS 引擎、会话按需 fork、多会话共享一个 host（4 会话再省 33%）、插件是 `.so`。

顺带放上 9 个入口的完整主榜：rpi TUI 40.5、rpi CLI -p 56.5、rpi RPC 73.0、WorkRPi 无头 99.5、rpi web 101.2、pi 1.11 137.0、WorkRPi 桌面 414.0、opencode CLI 605.8、OpenCode Rune 629.6 MiB。

## 链接与话题

- 完整报告：https://davidhinton-xcpc.github.io/pi-rust/rpi-perf-2026-12/
- 数据与原始 JSON：https://github.com/DavidHinton-xcpc/rpi-benchmarks
- 在线试玩三个官方界面：https://davidhinton-xcpc.github.io/rpi-ui-demo/
- 官网：https://rpi.bigfisharc.cn/
- 项目仓库：https://github.com/bigfish1913/pi-rust
- WorkRPi 桌面端：https://github.com/pi-rust/rpi-work

`#Rust #AIAgent #codingagent #性能测试 #内存优化 #开源项目 #rpi`

## 图文总览

![17 图总览](/images/blog/bench/xhs-contact-sheet.png)

*17 页 1080×1440 图文总览；单页 PNG、HTML 源文件与 PDF 见素材包。*

## 素材包内容

| 路径 | 说明 |
| --- | --- |
| `article.md` | 同一基准使用的 rpi 项目介绍原稿 |
| `caption.md` | 小红书标题、短正文、直链与话题 |
| `build-noqr.py` | 无二维码版的完整生成脚本 |
| `slides-noqr/01.html`–`17.html` | 17 页 HTML 幻灯片源文件 |
| `images/01.png`–`17.png` | 17 张成品图 |
| `images/00-contact-sheet.png` | 17 图总览 |
| `assets/` | 徽标、架构图、界面截图等离线素材 |
| `rpi-benchmark-xhs-2026-12-noqr.pdf` | 17 页 PDF 版 |
| `README.md` | 素材包说明与复现命令 |

方法学边界与测量口径另见[入口内存与并发基准方法论](/rpi/entry-memory-benchmark)。
