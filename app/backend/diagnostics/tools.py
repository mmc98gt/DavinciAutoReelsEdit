from __future__ import annotations

import shutil
import subprocess
from pathlib import Path


def command_available(name: str) -> bool:
    return shutil.which(name) is not None


def run_json_command(args: list[str]) -> dict | None:
    try:
        completed = subprocess.run(args, capture_output=True, check=True, text=True, timeout=30)
    except (subprocess.SubprocessError, FileNotFoundError):
        return None
    import json

    try:
        return json.loads(completed.stdout)
    except json.JSONDecodeError:
        return None


def safe_relative(path: str | Path, root: str | Path) -> str:
    try:
        return str(Path(path).resolve().relative_to(Path(root).resolve()))
    except ValueError:
        return str(path)

