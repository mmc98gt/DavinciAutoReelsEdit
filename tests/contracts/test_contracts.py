from __future__ import annotations

import unittest

from app.backend.contracts import (
    AudioAnalysis,
    AudioSegment,
    ContractError,
    EditDecisionPlan,
    TimelineInfo,
    AudioMain,
    VideoEdit,
    ProjectConfig,
    ProjectPaths,
    ProviderConfig,
)


class ContractTests(unittest.TestCase):
    def test_audio_analysis_validates_segment_bounds(self) -> None:
        analysis = AudioAnalysis(
            audio_file="voice.wav",
            duration_sec=2.0,
            language="es",
            segments=[AudioSegment(id="seg_001", start_sec=0.0, end_sec=3.0, text="Hola")],
        )

        with self.assertRaises(ContractError):
            analysis.validate()

    def test_edit_decision_plan_requires_auditable_reason(self) -> None:
        plan = EditDecisionPlan(
            timeline=TimelineInfo(name="test", fps=30, resolution="1080x1920", duration_sec=2.0),
            audio_main=AudioMain(file="voice.wav"),
            video_edits=[
                VideoEdit(
                    segment_id="seg_001",
                    source_file="clip.mp4",
                    source_in_sec=0.0,
                    source_out_sec=1.0,
                    record_in_sec=0.0,
                    record_out_sec=1.0,
                    track=1,
                    fit="trim_to_segment",
                    confidence=0.8,
                    reason="",
                )
            ],
        )

        with self.assertRaises(ContractError):
            plan.validate()

    def test_local_only_rejects_cloud_policy(self) -> None:
        config = ProjectConfig(
            name="test",
            paths=ProjectPaths(root_path="/tmp/test"),
            providers=ProviderConfig(provider_policy="cloud", privacy="local_only"),
        )

        with self.assertRaises(ContractError):
            config.validate()


if __name__ == "__main__":
    unittest.main()
