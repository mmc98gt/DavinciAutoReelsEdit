from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol

from app.backend.contracts import AudioAnalysis, VisualAnalysis


class TranscriptionProvider(Protocol):
    id: str
    name: str

    def transcribe(self, audio_file: str) -> AudioAnalysis:
        ...


class SceneDetectionProvider(Protocol):
    id: str
    name: str

    def analyze(self, video_file: str, cache_dir: str) -> VisualAnalysis:
        ...


@dataclass(slots=True)
class ProviderRegistry:
    transcription: dict[str, TranscriptionProvider]
    scene_detection: dict[str, SceneDetectionProvider]

    def get_transcriber(self, provider_id: str) -> TranscriptionProvider:
        return self.transcription[provider_id]

    def get_scene_detector(self, provider_id: str) -> SceneDetectionProvider:
        return self.scene_detection[provider_id]

    def list_providers(self) -> dict[str, list[dict[str, str]]]:
        return {
            "transcription": [
                {"id": provider.id, "name": provider.name} for provider in self.transcription.values()
            ],
            "scene_detection": [
                {"id": provider.id, "name": provider.name} for provider in self.scene_detection.values()
            ],
        }


def default_registry() -> ProviderRegistry:
    from app.backend.audio.local_transcriber import LocalSidecarTranscriber
    from app.backend.vision.local_scene_detector import LocalBasicSceneDetector

    transcriber = LocalSidecarTranscriber()
    scene_detector = LocalBasicSceneDetector()
    return ProviderRegistry(
        transcription={transcriber.id: transcriber},
        scene_detection={scene_detector.id: scene_detector},
    )

