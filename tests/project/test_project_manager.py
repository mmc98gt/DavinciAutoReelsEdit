from __future__ import annotations

import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from app.backend.project.manager import ProjectManager


class ProjectManagerTests(unittest.TestCase):
    def test_project_can_be_created_saved_and_reopened(self) -> None:
        with TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            manager = ProjectManager(app_home=tmp_path / "home")
            project = manager.create_project("Demo", tmp_path / "demo")
            project.paths.raw_video_folder = str(tmp_path / "demo" / "raw")
            project.providers.cloud_provider = "openai"
            project.providers.cloud_base_url = "https://api.example.test"
            project.providers.cloud_api_key = "sk-test"
            project.providers.transcription_model = "whisper-large"
            Path(project.paths.raw_video_folder).mkdir()
            manager.save_project(project)

            reopened = manager.open_project(tmp_path / "demo")

        self.assertEqual(reopened.name, "Demo")
        self.assertEqual(reopened.paths.raw_video_folder, str(tmp_path / "demo" / "raw"))
        self.assertEqual(reopened.providers.cloud_provider, "openai")
        self.assertEqual(reopened.providers.cloud_api_key, "sk-test")
        self.assertEqual(reopened.providers.transcription_model, "whisper-large")


if __name__ == "__main__":
    unittest.main()
