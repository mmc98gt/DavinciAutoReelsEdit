from __future__ import annotations

import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from app.backend.audio.local_transcriber import LocalSidecarTranscriber
from app.backend.vision.local_scene_detector import LocalBasicSceneDetector


class LocalProviderTests(unittest.TestCase):
    def test_sidecar_transcriber_uses_text_file(self) -> None:
        with TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            audio = tmp_path / "voice.wav"
            audio.write_bytes(b"fake")
            audio.with_suffix(".txt").write_text("Primera frase. Segunda frase.", encoding="utf-8")

            analysis = LocalSidecarTranscriber().transcribe(str(audio))

        self.assertEqual(len(analysis.segments), 2)
        self.assertEqual(analysis.segments[0].text, "Primera frase.")

    def test_basic_scene_detector_generates_scenes_without_ffmpeg(self) -> None:
        with TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            video = tmp_path / "clip_entreno.mp4"
            video.write_bytes(b"fake")

            analysis = LocalBasicSceneDetector().analyze(str(video), str(tmp_path / "cache"))

        self.assertEqual(analysis.source_file, str(video))
        self.assertTrue(analysis.scenes)
        self.assertIn("entreno", analysis.scenes[0].tags)


if __name__ == "__main__":
    unittest.main()
