from __future__ import annotations

import argparse
import json
import mimetypes
from dataclasses import asdict
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

from app.backend.dialogs import pick_path
from app.backend.models.registry import default_registry
from app.backend.orchestrator.jobs import LocalJobRunner
from app.backend.project.manager import ProjectManager, project_config_from_dict

DEFAULT_HOST = "127.0.0.1"
DEFAULT_PORT = 8765


def main() -> None:
    parser = argparse.ArgumentParser(description="AutoReelGen local app")
    parser.add_argument("--host", default=DEFAULT_HOST)
    parser.add_argument("--port", type=int, default=DEFAULT_PORT)
    args = parser.parse_args()
    try:
        import uvicorn

        uvicorn.run("app.backend.api.app:app", host=args.host, port=args.port, reload=False)
    except ImportError:
        run_stdlib_server(args.host, args.port)


def run_stdlib_server(host: str = DEFAULT_HOST, port: int = DEFAULT_PORT) -> None:
    frontend_dir = Path(__file__).resolve().parents[1] / "frontend" / "src"
    manager = ProjectManager()
    runner = LocalJobRunner()
    registry = default_registry()

    class Handler(SimpleHTTPRequestHandler):
        def __init__(self, *args, **kwargs) -> None:
            super().__init__(*args, directory=str(frontend_dir), **kwargs)

        def do_GET(self) -> None:  # noqa: N802
            route = urlparse(self.path).path
            if route == "/api/health":
                return self.send_json({"status": "ok", "app": "AutoReelGen"})
            if route == "/api/providers":
                return self.send_json(registry.list_providers())
            if route == "/api/projects/last":
                project = manager.get_last_project()
                return self.send_json(asdict(project) if project else None)
            if route == "/api/files":
                return self.send_local_file()
            if route == "/api/dialog/path":
                return self.send_dialog_path()
            if route in {"/", "/index.html"}:
                self.path = "/index.html"
            elif route.startswith("/static/"):
                self.path = route.removeprefix("/static")
            return super().do_GET()

        def do_POST(self) -> None:  # noqa: N802
            route = urlparse(self.path).path
            try:
                payload = self.read_json()
                if route == "/api/projects":
                    project = manager.create_project(payload["name"], payload["root_path"])
                    return self.send_json(asdict(project))
                if route == "/api/projects/open":
                    return self.send_json(asdict(manager.open_project(payload["root_path"])))
                if route == "/api/jobs/analyze":
                    project = project_config_from_dict(payload["project"])
                    manager.save_project(project)
                    return self.send_json(runner.enqueue_analysis(project))
                self.send_error(404)
            except Exception as exc:  # noqa: BLE001
                self.send_json({"detail": str(exc)}, status=400)

        def do_PUT(self) -> None:  # noqa: N802
            route = urlparse(self.path).path
            try:
                payload = self.read_json()
                if route == "/api/projects":
                    project = project_config_from_dict(payload)
                    manager.save_project(project)
                    return self.send_json(asdict(project))
                self.send_error(404)
            except Exception as exc:  # noqa: BLE001
                self.send_json({"detail": str(exc)}, status=400)

        def read_json(self) -> dict:
            length = int(self.headers.get("content-length", "0"))
            data = self.rfile.read(length)
            return json.loads(data.decode("utf-8")) if data else {}

        def send_json(self, payload: object, status: int = 200) -> None:
            data = json.dumps(payload, ensure_ascii=False, default=str).encode("utf-8")
            self.send_response(status)
            self.send_header("content-type", "application/json; charset=utf-8")
            self.send_header("content-length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def send_local_file(self) -> None:
            query = parse_qs(urlparse(self.path).query)
            raw_path = query.get("path", [""])[0]
            candidate = Path(raw_path).expanduser().resolve()
            if not candidate.exists() or not candidate.is_file():
                self.send_error(404)
                return
            data = candidate.read_bytes()
            mime_type = mimetypes.guess_type(candidate.name)[0] or "application/octet-stream"
            self.send_response(200)
            self.send_header("content-type", mime_type)
            self.send_header("content-length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def send_dialog_path(self) -> None:
            query = parse_qs(urlparse(self.path).query)
            kind = query.get("kind", [""])[0]
            if kind not in {"project_dir", "raw_dir", "audio_file"}:
                self.send_json({"detail": "Invalid dialog kind"}, status=400)
                return
            try:
                self.send_json({"path": pick_path(kind)})
            except Exception as exc:  # noqa: BLE001
                self.send_json({"detail": str(exc)}, status=400)

    print(f"AutoReelGen running at http://{host}:{port}")
    ThreadingHTTPServer((host, port), Handler).serve_forever()


if __name__ == "__main__":
    main()
