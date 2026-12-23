"""读取项目元数据和构建路径。"""

import os
from pathlib import Path
import subprocess
import sys
import tomllib

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
PACKAGE = "desktop_demo"
PACKAGES = {PACKAGE: SRC}
APP = "DesktopDemo"
VERSION = tomllib.loads((ROOT / "pyproject.toml").read_text("utf-8"))["project"][
    "version"
]
ARCHIVE = f"{APP}-{VERSION}-Windows-x64"


def environment(stage):
    env = os.environ.copy()
    for name in list(env):
        if name.startswith(("PYTHON", "QT_", "QML")):
            del env[name]

    env.update(
        PYTHONNOUSERSITE="1",
        PYTHONUTF8="1",
        PYTHONDONTWRITEBYTECODE="1",
        TEMP=str(stage),
        TMP=str(stage),
        PYINSTALLER_CONFIG_DIR=str(stage / "cache"),
    )
    return env


def run(stage, name, args, *, env=None, cwd=None, timeout=900):
    log = stage / f"{name}.log"
    print(f"{name} -> {log}", flush=True)
    with log.open("wb") as stream:
        result = subprocess.run(
            args,
            cwd=cwd or stage,
            env=env or environment(stage),
            stdout=stream,
            stderr=subprocess.STDOUT,
            timeout=timeout,
        )
    if result.returncode:
        print(log.read_text(encoding="utf8", errors="replace")[-2200:], file=sys.stderr)
        raise RuntimeError(f"{name} failed ({result.returncode}): {log}")
