from __future__ import annotations

import unittest

from app.backend.timecode import frames_to_seconds, seconds_to_frames, seconds_to_timecode


class TimecodeTests(unittest.TestCase):
    def test_seconds_to_frames_round_trip(self) -> None:
        frames = seconds_to_frames(1.5, 30)

        self.assertEqual(frames, 45)
        self.assertEqual(frames_to_seconds(frames, 30), 1.5)

    def test_seconds_to_timecode(self) -> None:
        self.assertEqual(seconds_to_timecode(65.5, 30), "00:01:05:15")


if __name__ == "__main__":
    unittest.main()
