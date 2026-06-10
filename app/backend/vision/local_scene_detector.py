from __future__ import annotations

import subprocess
from pathlib import Path

from app.backend.contracts import SceneAssets, SceneScores, VisualAnalysis, VisualMetadata, VisualScene
from app.backend.ingest.scanner import file_sha256, probe_media


class LocalBasicSceneDetector:
    id = "local_basic_scene_detector"
    name = "Local basic scene detector"

    def analyze(self, video_file: str, cache_dir: str) -> VisualAnalysis:
        path = Path(video_file)
        metadata = probe_media(path) or {}
        duration = float(metadata.get("duration_sec") or 8.0)
        fps = float(metadata.get("fps") or 30.0)
        resolution = metadata.get("resolution") or "unknown"
        scenes = self._build_scenes(path, duration, Path(cache_dir))
        analysis = VisualAnalysis(
            source_file=str(path),
            file_hash=file_sha256(path) if path.exists() else "sha256:missing",
            metadata=VisualMetadata(duration_sec=round(duration, 3), fps=fps, resolution=resolution),
            scenes=scenes,
        )
        analysis.validate()
        return analysis

    def _build_scenes(self, path: Path, duration: float, cache_dir: Path) -> list[VisualScene]:
        scene_length = 4.0
        scene_count = max(1, int((duration + scene_length - 0.001) // scene_length))
        scenes: list[VisualScene] = []
        for index in range(scene_count):
            start = round(index * scene_length, 3)
            end = round(min(duration, start + scene_length), 3)
            if end <= start:
                continue
            scene_id = f"{path.stem}_s{index + 1:03d}"
            thumbnail = self._extract_thumbnail(path, cache_dir, scene_id, start + ((end - start) / 2))
            scenes.append(
                VisualScene(
                    scene_id=scene_id,
                    start_sec=start,
                    end_sec=end,
                    caption=f"Escena de {path.stem}",
                    tags=tags_from_filename(path.stem),
                    scores=SceneScores(quality=0.6, motion=0.5, face_presence=0.0, stability=0.6),
                    assets=SceneAssets(thumbnail=thumbnail),
                )
            )
        return scenes

    @staticmethod
    def _extract_thumbnail(path: Path, cache_dir: Path, scene_id: str, timestamp: float) -> str | None:
        cache_dir.mkdir(parents=True, exist_ok=True)
        output = cache_dir / f"{scene_id}.jpg"
        if output.exists():
            return str(output)
        try:
            subprocess.run(
                [
                    "ffmpeg",
                    "-y",
                    "-ss",
                    str(max(timestamp, 0)),
                    "-i",
                    str(path),
                    "-frames:v",
                    "1",
                    "-q:v",
                    "4",
                    str(output),
                ],
                capture_output=True,
                check=True,
                timeout=45,
            )
        except (subprocess.SubprocessError, FileNotFoundError):
            return None
        return str(output)


def tags_from_filename(stem: str) -> list[str]:
    tags = [part.lower() for part in stem.replace("-", "_").split("_") if len(part) > 2]
    return tags or ["video"]

