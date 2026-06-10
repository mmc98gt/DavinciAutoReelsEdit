from __future__ import annotations

import subprocess
import sys
from pathlib import Path
from typing import Literal

DialogKind = Literal["project_dir", "raw_dir", "audio_file"]


def pick_path(kind: DialogKind) -> str:
    if sys.platform == "darwin":
        return pick_path_macos(kind)
    return pick_path_tk(kind)


def pick_path_macos(kind: DialogKind) -> str:
    if kind in {"project_dir", "raw_dir"}:
        prompt = "Selecciona la carpeta del proyecto" if kind == "project_dir" else "Selecciona la carpeta de brutos"
        script = f'POSIX path of (choose folder with prompt "{prompt}")'
    else:
        script = 'POSIX path of (choose file with prompt "Selecciona el audio principal")'
    completed = subprocess.run(
        ["osascript", "-e", script],
        capture_output=True,
        check=True,
        text=True,
        timeout=120,
    )
    return completed.stdout.strip()


def pick_path_tk(kind: DialogKind) -> str:
    import tkinter as tk
    from tkinter import filedialog

    root = tk.Tk()
    root.withdraw()
    root.update()
    try:
        if kind in {"project_dir", "raw_dir"}:
            title = "Selecciona la carpeta del proyecto" if kind == "project_dir" else "Selecciona la carpeta de brutos"
            selected = filedialog.askdirectory(title=title)
        else:
            selected = filedialog.askopenfilename(
                title="Selecciona el audio principal",
                filetypes=[
                    ("Audio", "*.wav *.mp3 *.m4a *.aac *.flac *.ogg *.opus *.aiff *.aif"),
                    ("Todos los archivos", "*.*"),
                ],
            )
    finally:
        root.destroy()
    return str(Path(selected).expanduser()) if selected else ""

