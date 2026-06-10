from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable, Generic, Literal, TypeVar
from uuid import uuid4

from app.backend.contracts import utc_now_iso

T = TypeVar("T")


@dataclass(slots=True)
class LocalJob(Generic[T]):
    id: str
    status: Literal["queued", "running", "success", "failed"]
    created_at: str
    updated_at: str
    message: str = ""
    result: T | None = None
    error: str | None = None


@dataclass(slots=True)
class LocalJobQueue:
    jobs: dict[str, LocalJob] = field(default_factory=dict)

    def submit(self, work: Callable[[], T]) -> LocalJob[T]:
        job = LocalJob[T](id=str(uuid4()), status="queued", created_at=utc_now_iso(), updated_at=utc_now_iso())
        self.jobs[job.id] = job
        self._run(job, work)
        return job

    def get(self, job_id: str) -> LocalJob | None:
        return self.jobs.get(job_id)

    def _run(self, job: LocalJob[T], work: Callable[[], T]) -> None:
        job.status = "running"
        job.updated_at = utc_now_iso()
        try:
            job.result = work()
            job.status = "success"
            job.message = "Job completed"
        except Exception as exc:  # noqa: BLE001 - queue stores failures for UI/reporting.
            job.status = "failed"
            job.error = str(exc)
            job.message = "Job failed"
        finally:
            job.updated_at = utc_now_iso()

