"""Run the offline provider with and without a text_stats tool."""

import json
import os
from pathlib import Path
import subprocess
import tempfile

from check_extension import build


def run(provider, tool=None):
    with tempfile.TemporaryDirectory(prefix="rpi-blog-") as folder:
        cmd = [os.environ.get("RPI_BIN", "rpi"), "--offline", "--local-only",
               "--no-session", "--extension", provider, "--provider", "docs-demo",
               "--model", "demo", "--mode", "json"]
        if tool:
            cmd.extend(["--extension", tool, "--tools", "text_stats"])
        output = subprocess.check_output(
            [*cmd, "-p", "demo"], cwd=folder, stdin=subprocess.DEVNULL,
            env={**os.environ, "RPI_CODING_AGENT_DIR": str(Path(folder) / "agent")},
            encoding="utf-8", timeout=60,
        )
    events = [json.loads(line) for line in output.splitlines() if line.strip()]
    calls = [e for e in events if e["type"] == "tool_execution_end"]
    result = events[-1]
    if result["type"] != "result":
        raise RuntimeError("Missing final result")
    print(result["outcome"], f"calls={len(calls)}", result["finalText"])
    for call in calls:
        print(call["toolName"], f"isError={call['isError']}", call["result"].get("details"))


if __name__ == "__main__":
    provider = build("rpi-demo-provider")
    run(provider)
    run(provider, build("rpi-text-stats"))
