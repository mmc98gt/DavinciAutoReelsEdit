from __future__ import annotations

import json
import sqlite3
from dataclasses import asdict
from pathlib import Path
from typing import Any

from app.backend.contracts import ProjectConfig


class SQLiteStore:
    def __init__(self, db_path: str | Path) -> None:
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)

    def connect(self) -> sqlite3.Connection:
        connection = sqlite3.connect(self.db_path)
        connection.row_factory = sqlite3.Row
        return connection

    def initialize(self) -> None:
        with self.connect() as connection:
            connection.execute(
                """
                create table if not exists projects (
                    root_path text primary key,
                    name text not null,
                    project_file text not null,
                    updated_at text not null,
                    config_json text not null
                )
                """
            )
            connection.execute(
                """
                create table if not exists jobs (
                    id text primary key,
                    project_root text not null,
                    status text not null,
                    message text not null,
                    created_at text not null,
                    updated_at text not null,
                    payload_json text not null
                )
                """
            )

    def upsert_project(self, config: ProjectConfig, project_file: str) -> None:
        with self.connect() as connection:
            connection.execute(
                """
                insert into projects(root_path, name, project_file, updated_at, config_json)
                values (?, ?, ?, ?, ?)
                on conflict(root_path) do update set
                    name=excluded.name,
                    project_file=excluded.project_file,
                    updated_at=excluded.updated_at,
                    config_json=excluded.config_json
                """,
                (
                    config.paths.root_path,
                    config.name,
                    project_file,
                    config.updated_at,
                    json.dumps(asdict(config), ensure_ascii=False),
                ),
            )

    def get_last_project(self) -> dict[str, Any] | None:
        with self.connect() as connection:
            row = connection.execute(
                "select * from projects order by updated_at desc limit 1"
            ).fetchone()
        return dict(row) if row else None

    def upsert_job(self, job: dict[str, Any]) -> None:
        with self.connect() as connection:
            connection.execute(
                """
                insert into jobs(id, project_root, status, message, created_at, updated_at, payload_json)
                values (?, ?, ?, ?, ?, ?, ?)
                on conflict(id) do update set
                    status=excluded.status,
                    message=excluded.message,
                    updated_at=excluded.updated_at,
                    payload_json=excluded.payload_json
                """,
                (
                    job["id"],
                    job["project_root"],
                    job["status"],
                    job.get("message", ""),
                    job["created_at"],
                    job["updated_at"],
                    json.dumps(job.get("payload", {}), ensure_ascii=False),
                ),
            )

    def list_jobs(self, project_root: str) -> list[dict[str, Any]]:
        with self.connect() as connection:
            rows = connection.execute(
                "select * from jobs where project_root = ? order by created_at desc",
                (project_root,),
            ).fetchall()
        return [dict(row) for row in rows]

