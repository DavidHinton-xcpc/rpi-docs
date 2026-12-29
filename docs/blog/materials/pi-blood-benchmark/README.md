# PI · RPI · PI Blood 横向基准材料

本目录保存公开报告 `index.html`、n=15 / n=11 mock 基准原始 JSON、Xing4.1-Preview 真模型 5 轮原始 JSON、Linux 测量脚本与运行日志。

全部材料已去除凭据与私有配置；真模型文献中的 API Key 仅以环境变量或 [REDACTED] 表示。

- `index.html`：完整中文横向报告（逐项分析和代码级原因）
- `raw_mock_bench_n15.json` / `raw_mock_bench_n11.json`：mock 模型每轮原始数据
- `raw_real_xing5.json`：真模型每轮原始数据
- `compare_linux.py` / `run_real.py`：可复现脚本
- `bench_run15.log`：n=15 运行日志
