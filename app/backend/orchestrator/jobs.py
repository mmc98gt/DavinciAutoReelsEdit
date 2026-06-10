from __future__ import annotations

from dataclasses import asdict
from pathlib import Path
from uuid import uuid4

from app.backend.contracts import ExportResult, MediaInventory, ProjectConfig, VisualAnalysis, utc_now_iso
from app.backend.exporters.fcpxml_exporter import FcpXmlExporter
from app.backend.exporters.json_exporter import JsonExporter
from app.backend.exporters.resolve_exporter import ResolveExporter
from app.backend.ingest.scanner import scan_media_folder
from app.backend.jsonio import write_json
from app.backend.models.registry import default_registry
from app.backend.planner.basic_planner import BasicPlanner
from app.backend.orchestrator.queue import LocalJobQueue


class LocalJobRunner:
    def __init__(self) -> None:
        self.registry = default_registry()
        self.planner = BasicPlanner()
        self.queue: LocalJobQueue[dict] = LocalJobQueue()

    def enqueue_analysis(self, config: ProjectConfig) -> dict:
        job = self.queue.submit(lambda: self.run_analysis(config))
        if job.status == "failed":
            raise RuntimeError(job.error or "Analysis job failed")
        result = job.result or {}
        result["queue_job_id"] = job.id
        return result

    def run_analysis(self, config: ProjectConfig) -> dict:
        config.validate(require_existing_paths=False)
        job_id = str(uuid4())
        project_root = Path(config.paths.root_path)
        artifacts_dir = project_root / "artifacts"
        cache_dir = project_root / "cache" / "thumbs"
        exports_dir = project_root / "exports"
        artifacts_dir.mkdir(parents=True, exist_ok=True)
        exports_dir.mkdir(parents=True, exist_ok=True)

        inventory = scan_media_folder(config.paths.raw_video_folder) if config.paths.raw_video_folder else MediaInventory(items=[])
        write_json(artifacts_dir / "media_inventory.json", asdict(inventory))

        transcriber = self.registry.get_transcriber(config.providers.transcription)
        audio = transcriber.transcribe(config.paths.main_audio_file)
        write_json(artifacts_dir / "audio_analysis.json", asdict(audio))

        scene_detector = self.registry.get_scene_detector(config.providers.scene_detection)
        visuals: list[VisualAnalysis] = []
        media_errors: list[str] = []
        for item in inventory.items:
            if item.media_type != "video" or item.status == "error":
                if item.error:
                    media_errors.append(f"{item.path}: {item.error}")
                continue
            try:
                visual = scene_detector.analyze(item.path, str(cache_dir))
                visuals.append(visual)
                write_json(artifacts_dir / f"{Path(item.path).stem}.visual_analysis.json", asdict(visual))
            except Exception as exc:  # noqa: BLE001 - keep batch analysis resilient.
                media_errors.append(f"{item.path}: {exc}")

        if not visuals:
            raise RuntimeError("No video scenes were available to build an edit plan")

        timeline_name = f"AUTO_REEL_{utc_now_iso().replace(':', '').replace('-', '')[:15]}"
        plan = self.planner.build_plan(
            audio=audio,
            visuals=visuals,
            timeline_name=timeline_name,
            fps=config.timeline.fps,
            resolution=config.timeline.resolution,
        )

        json_result = JsonExporter().export(plan, exports_dir)
        fcpxml_result = FcpXmlExporter().export(plan, exports_dir)
        resolve_result = ResolveExporter().export(plan, exports_dir)

        result = {
            "job_id": job_id,
            "status": "success",
            "warnings": media_errors + resolve_result.warnings + fcpxml_result.warnings,
            "inventory": asdict(inventory),
            "audio": asdict(audio),
            "visuals": [asdict(visual) for visual in visuals],
            "plan": asdict(plan),
            "exports": [asdict(json_result), asdict(fcpxml_result), asdict(resolve_result)],
        }
        write_json(artifacts_dir / "last_job_result.json", result)
        return result
