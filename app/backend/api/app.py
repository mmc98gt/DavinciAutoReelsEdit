from __future__ import annotations

from dataclasses import asdict
from pathlib import Path
from typing import Any

from app.backend.dialogs import pick_path
from app.backend.models.registry import default_registry
from app.backend.orchestrator.jobs import LocalJobRunner
from app.backend.project.manager import ProjectManager, project_config_from_dict

try:
    from fastapi import FastAPI, HTTPException, Query
    from fastapi.middleware.cors import CORSMiddleware
    from fastapi.responses import FileResponse
    from fastapi.staticfiles import StaticFiles
except ImportError:  # pragma: no cover - exercised by stdlib fallback server.
    FastAPI = None  # type: ignore[assignment]


def create_app() -> Any:
    if FastAPI is None:
        raise RuntimeError("FastAPI is not installed")

    manager = ProjectManager()
    runner = LocalJobRunner()
    registry = default_registry()
    api = FastAPI(title="AutoReelGen Local API", version="0.1.0")
    api.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_methods=["*"],
        allow_headers=["*"],
    )

    frontend_dir = Path(__file__).resolve().parents[2] / "frontend" / "src"
    api.mount("/static", StaticFiles(directory=frontend_dir), name="static")

    @api.get("/")
    def index() -> FileResponse:
        return FileResponse(frontend_dir / "index.html")

    @api.get("/api/health")
    def health() -> dict[str, str]:
        return {"status": "ok", "app": "AutoReelGen"}

    @api.get("/api/files")
    def local_file(path: str = Query(...)) -> FileResponse:
        candidate = Path(path).expanduser().resolve()
        if not candidate.exists() or not candidate.is_file():
            raise HTTPException(status_code=404, detail="File not found")
        return FileResponse(candidate)

    @api.get("/api/dialog/path")
    def dialog_path(kind: str = Query(...)) -> dict[str, str]:
        if kind not in {"project_dir", "raw_dir", "audio_file"}:
            raise HTTPException(status_code=400, detail="Invalid dialog kind")
        try:
            return {"path": pick_path(kind)}
        except Exception as exc:  # noqa: BLE001
            raise HTTPException(status_code=400, detail=str(exc)) from exc

    @api.get("/api/providers")
    def providers() -> dict[str, list[dict[str, str]]]:
        return registry.list_providers()

    @api.get("/api/projects/last")
    def last_project() -> dict | None:
        project = manager.get_last_project()
        return asdict(project) if project else None

    @api.post("/api/projects")
    def create_project(payload: dict) -> dict:
        try:
            project = manager.create_project(payload["name"], payload["root_path"])
            return asdict(project)
        except Exception as exc:  # noqa: BLE001
            raise HTTPException(status_code=400, detail=str(exc)) from exc

    @api.post("/api/projects/open")
    def open_project(payload: dict) -> dict:
        try:
            return asdict(manager.open_project(payload["root_path"]))
        except Exception as exc:  # noqa: BLE001
            raise HTTPException(status_code=404, detail=str(exc)) from exc

    @api.put("/api/projects")
    def save_project(payload: dict) -> dict:
        try:
            project = project_config_from_dict(payload)
            manager.save_project(project)
            return asdict(project)
        except Exception as exc:  # noqa: BLE001
            raise HTTPException(status_code=400, detail=str(exc)) from exc

    @api.post("/api/jobs/analyze")
    def analyze(payload: dict) -> dict:
        try:
            project = project_config_from_dict(payload["project"])
            manager.save_project(project)
            return runner.enqueue_analysis(project)
        except Exception as exc:  # noqa: BLE001
            raise HTTPException(status_code=400, detail=str(exc)) from exc

    return api


app = create_app() if FastAPI is not None else None
