from __future__ import annotations

from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Literal

SCHEMA_VERSION = "0.1"


class ContractError(ValueError):
    """Raised when a data contract contains invalid values."""


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def ensure_non_negative(value: float, name: str) -> None:
    if value < 0:
        raise ContractError(f"{name} must be non-negative")


def ensure_range(start_sec: float, end_sec: float, label: str) -> None:
    ensure_non_negative(start_sec, f"{label}.start_sec")
    ensure_non_negative(end_sec, f"{label}.end_sec")
    if end_sec <= start_sec:
        raise ContractError(f"{label}.end_sec must be greater than start_sec")


def to_dict(value: Any) -> dict[str, Any]:
    return asdict(value)


@dataclass(slots=True)
class ProjectPaths:
    root_path: str
    raw_video_folder: str = ""
    main_audio_file: str = ""
    music_file: str | None = None


@dataclass(slots=True)
class TimelineConfig:
    fps: int = 30
    resolution: str = "1080x1920"
    duration_mode: Literal["audio", "fixed"] = "audio"
    platform_preset: str = "reels"

    def validate(self) -> None:
        if self.fps <= 0:
            raise ContractError("timeline.fps must be greater than zero")
        if "x" not in self.resolution:
            raise ContractError("timeline.resolution must use WIDTHxHEIGHT format")
        if self.duration_mode not in {"audio", "fixed"}:
            raise ContractError("timeline.duration_mode is invalid")


@dataclass(slots=True)
class ProviderConfig:
    provider_policy: Literal["local", "hybrid", "cloud"] = "local"
    privacy: Literal["local_only", "confirm_before_cloud_upload"] = "local_only"
    transcription: str = "local_sidecar_transcriber"
    scene_detection: str = "local_basic_scene_detector"
    transcription_model: str = "sidecar-text"
    vision_model: str = "basic-scenes"
    text_embedding_model: str = ""
    image_embedding_model: str = ""
    cloud_provider: str = ""
    cloud_base_url: str = ""
    cloud_api_key: str = ""

    def validate(self) -> None:
        if self.provider_policy == "cloud" and self.privacy == "local_only":
            raise ContractError("cloud provider policy is not allowed in local_only mode")


@dataclass(slots=True)
class ProjectConfig:
    name: str
    paths: ProjectPaths
    timeline: TimelineConfig = field(default_factory=TimelineConfig)
    providers: ProviderConfig = field(default_factory=ProviderConfig)
    schema_version: str = SCHEMA_VERSION
    created_at: str = field(default_factory=utc_now_iso)
    updated_at: str = field(default_factory=utc_now_iso)

    def validate(self, require_existing_paths: bool = False) -> None:
        if self.schema_version != SCHEMA_VERSION:
            raise ContractError(f"unsupported schema_version: {self.schema_version}")
        if not self.name.strip():
            raise ContractError("project.name is required")
        if not self.paths.root_path:
            raise ContractError("project.root_path is required")
        self.timeline.validate()
        self.providers.validate()
        if require_existing_paths:
            root = Path(self.paths.root_path)
            if not root.exists():
                raise ContractError(f"project root does not exist: {root}")
            if self.paths.raw_video_folder and not Path(self.paths.raw_video_folder).exists():
                raise ContractError(f"raw video folder does not exist: {self.paths.raw_video_folder}")
            if self.paths.main_audio_file and not Path(self.paths.main_audio_file).exists():
                raise ContractError(f"main audio file does not exist: {self.paths.main_audio_file}")


@dataclass(slots=True)
class MediaItem:
    path: str
    media_type: Literal["video", "audio", "unknown"]
    status: Literal["pending", "ready", "error"] = "pending"
    duration_sec: float | None = None
    fps: float | None = None
    resolution: str | None = None
    file_hash: str | None = None
    error: str | None = None


@dataclass(slots=True)
class MediaInventory:
    items: list[MediaItem]
    schema_version: str = SCHEMA_VERSION


@dataclass(slots=True)
class AudioSegment:
    id: str
    start_sec: float
    end_sec: float
    text: str
    keywords: list[str] = field(default_factory=list)
    visual_intent: str = ""

    def validate(self) -> None:
        ensure_range(self.start_sec, self.end_sec, f"audio segment {self.id}")
        if not self.text.strip():
            raise ContractError(f"audio segment {self.id} text is required")


@dataclass(slots=True)
class AudioAnalysis:
    audio_file: str
    duration_sec: float
    language: str
    segments: list[AudioSegment]
    beats: list[float] = field(default_factory=list)
    schema_version: str = SCHEMA_VERSION

    def validate(self) -> None:
        ensure_non_negative(self.duration_sec, "audio.duration_sec")
        if not self.segments:
            raise ContractError("audio.segments must not be empty")
        for segment in self.segments:
            segment.validate()
            if segment.end_sec > self.duration_sec + 0.001:
                raise ContractError(f"audio segment {segment.id} exceeds audio duration")


@dataclass(slots=True)
class SceneScores:
    quality: float = 0.5
    motion: float = 0.5
    face_presence: float = 0.0
    stability: float = 0.5


@dataclass(slots=True)
class SceneAssets:
    thumbnail: str | None = None
    embedding_id: str | None = None


@dataclass(slots=True)
class VisualScene:
    scene_id: str
    start_sec: float
    end_sec: float
    caption: str
    tags: list[str] = field(default_factory=list)
    scores: SceneScores = field(default_factory=SceneScores)
    assets: SceneAssets = field(default_factory=SceneAssets)

    def validate(self) -> None:
        ensure_range(self.start_sec, self.end_sec, f"visual scene {self.scene_id}")
        if not self.caption.strip():
            raise ContractError(f"visual scene {self.scene_id} caption is required")


@dataclass(slots=True)
class VisualMetadata:
    duration_sec: float
    fps: float
    resolution: str


@dataclass(slots=True)
class VisualAnalysis:
    source_file: str
    file_hash: str
    metadata: VisualMetadata
    scenes: list[VisualScene]
    schema_version: str = SCHEMA_VERSION

    def validate(self) -> None:
        ensure_non_negative(self.metadata.duration_sec, "visual.metadata.duration_sec")
        if self.metadata.fps <= 0:
            raise ContractError("visual.metadata.fps must be greater than zero")
        if not self.scenes:
            raise ContractError("visual.scenes must not be empty")
        for scene in self.scenes:
            scene.validate()
            if scene.end_sec > self.metadata.duration_sec + 0.001:
                raise ContractError(f"visual scene {scene.scene_id} exceeds media duration")


@dataclass(slots=True)
class TimelineInfo:
    name: str
    fps: int
    resolution: str
    duration_sec: float


@dataclass(slots=True)
class AudioMain:
    file: str
    track: int = 1
    record_sec: float = 0.0


@dataclass(slots=True)
class VideoEdit:
    segment_id: str
    source_file: str
    source_in_sec: float
    source_out_sec: float
    record_in_sec: float
    record_out_sec: float
    track: int
    fit: str
    confidence: float
    reason: str
    alternatives: list[str] = field(default_factory=list)

    def validate(self) -> None:
        ensure_range(self.source_in_sec, self.source_out_sec, f"edit {self.segment_id} source")
        ensure_range(self.record_in_sec, self.record_out_sec, f"edit {self.segment_id} record")
        if not 0 <= self.confidence <= 1:
            raise ContractError(f"edit {self.segment_id} confidence must be between 0 and 1")
        if not self.reason.strip():
            raise ContractError(f"edit {self.segment_id} reason is required")


@dataclass(slots=True)
class Marker:
    time_sec: float
    color: str
    name: str
    note: str = ""


@dataclass(slots=True)
class EditDecisionPlan:
    timeline: TimelineInfo
    audio_main: AudioMain
    video_edits: list[VideoEdit]
    markers: list[Marker] = field(default_factory=list)
    schema_version: str = SCHEMA_VERSION

    def validate(self) -> None:
        if self.timeline.fps <= 0:
            raise ContractError("timeline.fps must be greater than zero")
        ensure_non_negative(self.timeline.duration_sec, "timeline.duration_sec")
        if not self.video_edits:
            raise ContractError("video_edits must not be empty")
        last_record_out = 0.0
        for edit in self.video_edits:
            edit.validate()
            if edit.record_out_sec > self.timeline.duration_sec + 0.001:
                raise ContractError(f"edit {edit.segment_id} exceeds timeline duration")
            if edit.record_in_sec < last_record_out - 0.001:
                raise ContractError(f"edit {edit.segment_id} overlaps previous edit")
            last_record_out = edit.record_out_sec


@dataclass(slots=True)
class ExportResult:
    target: str
    status: Literal["success", "failed"]
    timeline_name: str
    output_path: str | None = None
    warnings: list[str] = field(default_factory=list)
    created_at: str = field(default_factory=utc_now_iso)
    schema_version: str = SCHEMA_VERSION
