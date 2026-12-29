# 小红书正文（配 17 张图）

**标题**：同为 Rust 重写桌面端，Agent 真堆内存差 2.7 倍 ⚡

**正文**：

同一道修 Bug 题（shop_tdd，5 个 pytest 全绿、外部独立验收），两个「Rust 重写桌面端」跑 3 轮取中位数：

🔸 WorkRPi 桌面（GPUI）：峰值 RSS 414.0 MiB，真堆 Anon 121.1 MiB
🔸 OpenCode Rune：峰值 RSS 629.6 MiB，真堆 Anon 329.4 MiB

差距不在 GUI，在 Agent 运行时。Rune 去掉了 Electron / Chromium，GUI 本体确实只有 ~230 MiB；但 Agent 仍跑在 Bun 的 `opencode-cli serve --service`（340–522 MiB），空载 RSS 707.8 MiB。WorkRPi 把 GUI 和 Agent 运行时都做成 Rust 原生：单二进制、无 JS 引擎、会话按需 fork、多会话共享一个 host（4 会话再省 33%）、插件是 `.so`。

顺带放上 9 个入口的完整主榜：rpi TUI 40.5、rpi CLI -p 56.5、rpi RPC 73.0、WorkRPi 无头 99.5、rpi web 101.2、pi 1.11 137.0、WorkRPi 桌面 414.0、opencode CLI 605.8、OpenCode Rune 629.6 MiB。

📊 完整报告：https://davidhinton-xcpc.github.io/pi-rust/rpi-perf-2026-12/
🧾 数据与原始 JSON：https://github.com/DavidHinton-xcpc/rpi-benchmarks
🖥 在线试玩三个官方界面：https://davidhinton-xcpc.github.io/rpi-ui-demo/
🌐 官网：https://rpi.bigfisharc.cn/
⭐ 项目仓库：https://github.com/bigfish1913/pi-rust
🪟 WorkRPi 桌面端：https://github.com/pi-rust/rpi-work

#Rust #AIAgent #codingagent #性能测试 #内存优化 #开源项目 #rpi
