from __future__ import annotations

import unittest

from app.backend.orchestrator.queue import LocalJobQueue


class LocalJobQueueTests(unittest.TestCase):
    def test_queue_records_success_and_failure(self) -> None:
        queue: LocalJobQueue[dict] = LocalJobQueue()

        success = queue.submit(lambda: {"ok": True})
        failure = queue.submit(lambda: (_ for _ in ()).throw(RuntimeError("boom")))

        self.assertEqual(success.status, "success")
        self.assertEqual(success.result, {"ok": True})
        self.assertEqual(failure.status, "failed")
        self.assertEqual(failure.error, "boom")


if __name__ == "__main__":
    unittest.main()
