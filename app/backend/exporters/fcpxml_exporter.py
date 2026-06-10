from __future__ import annotations

from pathlib import Path
from xml.sax.saxutils import escape

from app.backend.contracts import EditDecisionPlan, ExportResult
from app.backend.timecode import seconds_to_frames


class FcpXmlExporter:
    target = "fcpxml"

    def export(self, plan: EditDecisionPlan, output_dir: str | Path) -> ExportResult:
        plan.validate()
        output_path = Path(output_dir) / f"{plan.timeline.name}.fcpxml"
        fps = plan.timeline.fps
        clips = []
        for index, edit in enumerate(plan.video_edits, start=1):
            duration_frames = seconds_to_frames(edit.record_out_sec - edit.record_in_sec, fps)
            offset_frames = seconds_to_frames(edit.record_in_sec, fps)
            start_frames = seconds_to_frames(edit.source_in_sec, fps)
            clips.append(
                f'        <asset-clip name="{escape(Path(edit.source_file).name)}" ref="r{index}" '
                f'offset="{offset_frames}/{fps}s" start="{start_frames}/{fps}s" '
                f'duration="{duration_frames}/{fps}s" tcFormat="NDF" />'
            )
        resources = []
        for index, edit in enumerate(plan.video_edits, start=1):
            resources.append(
                f'    <asset id="r{index}" name="{escape(Path(edit.source_file).name)}" '
                f'src="file://{escape(edit.source_file)}" hasVideo="1" />'
            )
        xml = "\n".join(
            [
                '<?xml version="1.0" encoding="UTF-8"?>',
                '<fcpxml version="1.10">',
                "  <resources>",
                *resources,
                "  </resources>",
                "  <library>",
                f'    <event name="{escape(plan.timeline.name)}">',
                f'      <project name="{escape(plan.timeline.name)}">',
                "        <sequence>",
                "          <spine>",
                *clips,
                "          </spine>",
                "        </sequence>",
                "      </project>",
                "    </event>",
                "  </library>",
                "</fcpxml>",
            ]
        )
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(xml, encoding="utf-8")
        return ExportResult(
            target=self.target,
            status="success",
            timeline_name=plan.timeline.name,
            output_path=str(output_path),
            warnings=["FCPXML basico generado como salida editable alternativa a Resolve."],
        )

