from __future__ import annotations

import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from app.backend.contracts import AudioMain, EditDecisionPlan, TimelineInfo, VideoEdit
from app.backend.exporters.fcpxml_exporter import FcpXmlExporter
from app.backend.exporters.json_exporter import JsonExporter


def sample_plan() -> EditDecisionPlan:
    return EditDecisionPlan(
        timeline=TimelineInfo(name="test_plan", fps=30, resolution="1080x1920", duration_sec=2.0),
        audio_main=AudioMain(file="voice.wav"),
        video_edits=[
            VideoEdit(
                segment_id="seg_001",
                source_file="/tmp/clip.mp4",
                source_in_sec=0.0,
                source_out_sec=2.0,
                record_in_sec=0.0,
                record_out_sec=2.0,
                track=1,
                fit="trim_to_segment",
                confidence=0.8,
                reason="Coincidencia basica.",
                alternatives=[],
            )
        ],
    )


class ExporterTests(unittest.TestCase):
    def test_json_exporter_writes_debuggable_plan(self) -> None:
        with TemporaryDirectory() as tmp:
            result = JsonExporter().export(sample_plan(), tmp)

            payload = json.loads(Path(result.output_path or "").read_text(encoding="utf-8"))

        self.assertEqual(result.status, "success")
        self.assertEqual(payload["timeline"]["name"], "test_plan")

    def test_fcpxml_exporter_writes_editable_fallback(self) -> None:
        with TemporaryDirectory() as tmp:
            result = FcpXmlExporter().export(sample_plan(), tmp)
            content = Path(result.output_path or "").read_text(encoding="utf-8")

        self.assertEqual(result.status, "success")
        self.assertTrue(content.startswith("<?xml"))


if __name__ == "__main__":
    unittest.main()
