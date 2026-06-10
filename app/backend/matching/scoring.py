from __future__ import annotations

from app.backend.contracts import AudioSegment, VisualScene


def score_scene(segment: AudioSegment, scene: VisualScene) -> float:
    segment_terms = {term.lower() for term in segment.keywords}
    scene_terms = {term.lower() for term in scene.tags}
    caption_terms = set(scene.caption.lower().split())
    overlap = len(segment_terms & (scene_terms | caption_terms))
    lexical_score = min(0.4, overlap * 0.12)
    quality_score = scene.scores.quality * 0.35
    stability_score = scene.scores.stability * 0.15
    motion_score = scene.scores.motion * 0.10
    return round(min(1.0, lexical_score + quality_score + stability_score + motion_score), 3)

