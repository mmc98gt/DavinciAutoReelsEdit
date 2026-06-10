from __future__ import annotations

from dataclasses import asdict
from pathlib import Path

from app.backend.contracts import ProjectConfig, ProjectPaths, utc_now_iso
from app.backend.jsonio import read_json, write_json
from app.backend.storage.sqlite_store import SQLiteStore

PROJECT_FILE = "autoreelgen.project.json"


class ProjectManager:
    def __init__(self, app_home: str | Path | None = None) -> None:
        self.app_home = Path(app_home) if app_home else default_app_home()
        self.app_home.mkdir(parents=True, exist_ok=True)
        self.store = SQLiteStore(self.app_home / "autoreelgen.sqlite")
        self.store.initialize()

    def create_project(self, name: str, root_path: str | Path) -> ProjectConfig:
        root = Path(root_path).expanduser().resolve()
        root.mkdir(parents=True, exist_ok=True)
        (root / "cache" / "thumbs").mkdir(parents=True, exist_ok=True)
        (root / "exports").mkdir(parents=True, exist_ok=True)
        config = ProjectConfig(name=name, paths=ProjectPaths(root_path=str(root)))
        config.validate()
        self.save_project(config)
        return config

    def save_project(self, config: ProjectConfig) -> Path:
        config.updated_at = utc_now_iso()
        config.validate(require_existing_paths=False)
        path = self.project_file(config.paths.root_path)
        write_json(path, asdict(config))
        self.store.upsert_project(config, str(path))
        return path

    def open_project(self, root_path: str | Path) -> ProjectConfig:
        payload = read_json(self.project_file(root_path))
        config = project_config_from_dict(payload)
        config.validate(require_existing_paths=False)
        self.store.upsert_project(config, str(self.project_file(root_path)))
        return config

    def get_last_project(self) -> ProjectConfig | None:
        record = self.store.get_last_project()
        if not record:
            return None
        project_file = record["project_file"]
        if not Path(project_file).exists():
            return None
        return self.open_project(Path(project_file).parent)

    @staticmethod
    def project_file(root_path: str | Path) -> Path:
        return Path(root_path).expanduser().resolve() / PROJECT_FILE


def project_config_from_dict(payload: dict) -> ProjectConfig:
    from app.backend.contracts import ProviderConfig, TimelineConfig

    return ProjectConfig(
        schema_version=payload.get("schema_version", "0.1"),
        name=payload["name"],
        paths=ProjectPaths(**payload["paths"]),
        timeline=TimelineConfig(**payload.get("timeline", {})),
        providers=ProviderConfig(**payload.get("providers", {})),
        created_at=payload.get("created_at") or utc_now_iso(),
        updated_at=payload.get("updated_at") or utc_now_iso(),
    )


def default_app_home() -> Path:
    preferred = Path.home() / ".autoreelgen"
    try:
        preferred.mkdir(parents=True, exist_ok=True)
        probe = preferred / ".write_test"
        probe.write_text("ok", encoding="utf-8")
        probe.unlink(missing_ok=True)
        return preferred
    except OSError:
        fallback = Path.cwd() / ".autoreelgen"
        fallback.mkdir(parents=True, exist_ok=True)
        return fallback
