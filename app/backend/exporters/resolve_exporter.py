from __future__ import annotations

import importlib.util
from pathlib import Path

from app.backend.contracts import EditDecisionPlan, ExportResult


class ResolveExporter:
    target = "resolve"

    def export(self, plan: EditDecisionPlan, output_dir: str | Path) -> ExportResult:
        plan.validate()
        if importlib.util.find_spec("DaVinciResolveScript") is None:
            return ExportResult(
                target=self.target,
                status="failed",
                timeline_name=plan.timeline.name,
                output_path=None,
                warnings=["DaVinciResolveScript no esta disponible; usa JSON/FCPXML generado como fallback."],
            )
        return ExportResult(
            target=self.target,
            status="failed",
            timeline_name=plan.timeline.name,
            output_path=None,
            warnings=["Resolve detectado, pero la creacion directa de timeline queda protegida para una iteracion posterior."],
        )

