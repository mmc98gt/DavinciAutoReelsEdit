from __future__ import annotations

from dataclasses import dataclass

from app.backend.contracts import (
    AudioAnalysis,
    AudioMain,
    EditDecisionPlan,
    Marker,
    TimelineInfo,
    VideoEdit,
    VisualAnalysis,
    VisualScene,
)
from app.backend.matching.scoring import score_scene


@dataclass(slots=True)
class Candidate:
    scene: VisualScene
    source_file: str
    score: float


class BasicPlanner:
    def build_plan(
        self,
        audio: AudioAnalysis,
        visuals: list[VisualAnalysis],
        timeline_name: str,
        fps: int,
        resolution: str,
    ) -> EditDecisionPlan:
        audio.validate()
        for visual in visuals:
            visual.validate()

        edits: list[VideoEdit] = []
        previous_source = ""
        all_candidates = flatten_scenes(visuals)
        for segment in audio.segments:
            ranked = sorted(
                (
                    Candidate(scene=scene, source_file=source_file, score=score_scene(segment, scene))
                    for source_file, scene in all_candidates
                ),
                key=lambda candidate: candidate.score,
                reverse=True,
            )
            if previous_source and len(ranked) > 1 and ranked[0].source_file == previous_source:
                ranked = ranked[1:] + ranked[:1]
            if not ranked:
                continue
            selected = ranked[0]
            previous_source = selected.source_file
            segment_duration = segment.end_sec - segment.start_sec
            source_duration = selected.scene.end_sec - selected.scene.start_sec
            source_out = selected.scene.start_sec + min(segment_duration, source_duration)
            alternatives = [candidate.scene.scene_id for candidate in ranked[1:4]]
            edits.append(
                VideoEdit(
                    segment_id=segment.id,
                    source_file=selected.source_file,
                    source_in_sec=selected.scene.start_sec,
                    source_out_sec=round(source_out, 3),
                    record_in_sec=segment.start_sec,
                    record_out_sec=segment.end_sec,
                    track=1,
                    fit="trim_to_segment",
                    confidence=selected.score,
                    reason=build_reason(segment, selected.scene, selected.score),
                    alternatives=alternatives,
                )
            )

        plan = EditDecisionPlan(
            timeline=TimelineInfo(
                name=timeline_name,
                fps=fps,
                resolution=resolution,
                duration_sec=audio.duration_sec,
            ),
            audio_main=AudioMain(file=audio.audio_file),
            video_edits=edits,
            markers=[Marker(time_sec=0.0, color="Green", name="Inicio", note="Primer segmento de audio.")],
        )
        plan.validate()
        return plan


def flatten_scenes(visuals: list[VisualAnalysis]) -> list[tuple[str, VisualScene]]:
    return [(visual.source_file, scene) for visual in visuals for scene in visual.scenes]


def build_reason(segment: object, scene: VisualScene, score: float) -> str:
    keywords = ", ".join(getattr(segment, "keywords", [])[:3])
    if keywords:
        return f"Coincidencia basica por {keywords}; escena {scene.scene_id}; confianza {score:.2f}."
    return f"Seleccion por calidad y disponibilidad de escena {scene.scene_id}; confianza {score:.2f}."

