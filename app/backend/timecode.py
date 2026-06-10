from __future__ import annotations


def seconds_to_frames(seconds: float, fps: int) -> int:
    if fps <= 0:
        raise ValueError("fps must be greater than zero")
    if seconds < 0:
        raise ValueError("seconds must be non-negative")
    return int(round(seconds * fps))


def frames_to_seconds(frames: int, fps: int) -> float:
    if fps <= 0:
        raise ValueError("fps must be greater than zero")
    if frames < 0:
        raise ValueError("frames must be non-negative")
    return frames / fps


def seconds_to_timecode(seconds: float, fps: int) -> str:
    total_frames = seconds_to_frames(seconds, fps)
    frames = total_frames % fps
    total_seconds = total_frames // fps
    secs = total_seconds % 60
    total_minutes = total_seconds // 60
    minutes = total_minutes % 60
    hours = total_minutes // 60
    return f"{hours:02d}:{minutes:02d}:{secs:02d}:{frames:02d}"

