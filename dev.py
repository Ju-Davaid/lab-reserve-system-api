"""开发服务器：监听 app 目录改动并自动重启 uvicorn"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

from watchfiles import PythonFilter, watch

from app.config import settings

ROOT = Path(__file__).resolve().parent
APP_DIR = ROOT / "app"


def spawn() -> subprocess.Popen:
    return subprocess.Popen(
        [
            sys.executable,
            "-m",
            "uvicorn",
            "app.main:app",
            "--app-dir",
            str(ROOT),
            "--host",
            settings.host,
            "--port",
            str(settings.port),
            "--root-path",
            settings.root_path,
        ]
    )


def main() -> None:
    proc = spawn()
    try:
        for changes in watch(APP_DIR, watch_filter=PythonFilter()):
            if changes:
                print("检测到 .py 改动，正在重启服务...", flush=True)
                proc.terminate()
                proc.wait()
                proc = spawn()
    except KeyboardInterrupt:
        print("\n已停止。", flush=True)
    finally:
        proc.terminate()
        proc.wait()


if __name__ == "__main__":
    main()
