from __future__ import annotations

import hashlib
from pathlib import Path

from app.backend.contracts import MediaInventory, MediaItem
from app.backend.diagnostics.tools import run_json_command

VIDEO_EXTENSIONS = {".mp4", ".mov", ".m4v", ".mkv", ".avi", ".webm"}
AUDIO_EXTENSIONS = {".wav", ".mp3", ".m4a", ".aac", ".flac", ".ogg"}


def scan_media_folder(folder: str | Path) -> MediaInventory:
    root = Path(folder).expanduser()
    items: list[MediaItem] = []
    if not root.exists():
        return MediaInventory(items=[MediaItem(path=str(root), media_type="unknown", status="error", error="Folder does not exist")])

    for path in sorted(p for p in root.rglob("*") if p.is_file()):
        suffix = path.suffix.lower()
        if suffix not in VIDEO_EXTENSIONS | AUDIO_EXTENSIONS:
            continue
        media_type = "video" if suffix in VIDEO_EXTENSIONS else "audio"
        item = MediaItem(path=str(path), media_type=media_type, status="ready", file_hash=file_sha256(path))
        metadata = probe_media(path)
        if metadata:
            item.duration_sec = metadata.get("duration_sec")
            item.fps = metadata.get("fps")
            item.resolution = metadata.get("resolution")
        items.append(item)

    return MediaInventory(items=items)


def file_sha256(path: str | Path, chunk_size: int = 1024 * 1024) -> str:
    digest = hashlib.sha256()
    with Path(path).open("rb") as handle:
        for chunk in iter(lambda: handle.read(chunk_size), b""):
            digest.update(chunk)
    return f"sha256:{digest.hexdigest()}"


def probe_media(path: str | Path) -> dict | None:
    payload = run_json_command(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_entries",
            "format=duration:stream=width,height,r_frame_rate",
            "-of",
            "json",
            str(path),
        ]
    )
    if not payload:
        return None
    duration_raw = payload.get("format", {}).get("duration")
    duration_sec = float(duration_raw) if duration_raw else None
    fps = None
    resolution = None
    for stream in payload.get("streams", []):
        if stream.get("width") and stream.get("height"):
            resolution = f"{stream['width']}x{stream['height']}"
        if stream.get("r_frame_rate") and stream["r_frame_rate"] != "0/0":
            num, den = stream["r_frame_rate"].split("/")
            fps = float(num) / float(den)
    return {"duration_sec": duration_sec, "fps": fps, "resolution": resolution}

