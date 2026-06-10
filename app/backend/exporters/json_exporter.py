from __future__ import annotations

from dataclasses import asdict
from pathlib import Path

from app.backend.contracts import EditDecisionPlan, ExportResult
from app.backend.jsonio import write_json


class JsonExporter:
    target = "json"

    def export(self, plan: EditDecisionPlan, output_dir: str | Path) -> ExportResult:
        plan.validate()
        output_path = Path(output_dir) / f"{plan.timeline.name}.edit_decision_plan.json"
        write_json(output_path, asdict(plan))
        return ExportResult(
            target=self.target,
            status="success",
            timeline_name=plan.timeline.name,
            output_path=str(output_path),
        )

