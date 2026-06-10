from __future__ import annotations

import unittest

from app.backend.contracts import (
    AudioAnalysis,
    AudioSegment,
    VisualAnalysis,
    VisualMetadata,
    VisualScene,
)
from app.backend.planner.basic_planner import BasicPlanner


class BasicPlannerTests(unittest.TestCase):
    def test_planner_builds_edit_for_each_segment_and_avoids_immediate_repetition(self) -> None:
        audio = AudioAnalysis(
            audio_file="voice.wav",
            duration_sec=4.0,
            language="es",
            segments=[
                AudioSegment(id="seg_001", start_sec=0.0, end_sec=2.0, text="Disciplina fuerte", keywords=["disciplina"]),
                AudioSegment(id="seg_002", start_sec=2.0, end_sec=4.0, text="Entreno constante", keywords=["entreno"]),
            ],
        )
        visual_a = VisualAnalysis(
            source_file="clip_a.mp4",
            file_hash="sha256:a",
            metadata=VisualMetadata(duration_sec=5.0, fps=30, resolution="1920x1080"),
            scenes=[
                VisualScene(
                    scene_id="clip_a_s001",
                    start_sec=0.0,
                    end_sec=3.0,
                    caption="disciplina entreno",
                    tags=["disciplina", "entreno"],
                )
            ],
        )
        visual_b = VisualAnalysis(
            source_file="clip_b.mp4",
            file_hash="sha256:b",
            metadata=VisualMetadata(duration_sec=5.0, fps=30, resolution="1920x1080"),
            scenes=[
                VisualScene(
                    scene_id="clip_b_s001",
                    start_sec=0.0,
                    end_sec=3.0,
                    caption="entreno detalle",
                    tags=["entreno"],
                )
            ],
        )

        plan = BasicPlanner().build_plan(audio, [visual_a, visual_b], "test", 30, "1080x1920")

        self.assertEqual(len(plan.video_edits), 2)
        self.assertEqual(plan.video_edits[0].source_file, "clip_a.mp4")
        self.assertEqual(plan.video_edits[1].source_file, "clip_b.mp4")
        self.assertTrue(plan.video_edits[0].reason)


if __name__ == "__main__":
    unittest.main()
