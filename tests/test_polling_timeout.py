from __future__ import annotations

from typing import Any
from unittest.mock import patch

import httpx
import pytest

from runwayml import (
    RunwayML,
    AsyncRunwayML,
    TaskFailedError,
    TaskTimeoutError,
    WorkflowInvocationTimeoutError,
)

RUNNING_TASK = {
    "id": "task-1",
    "createdAt": "2026-01-01T00:00:00Z",
    "status": "RUNNING",
    "progress": 0.76,
    "estimatedCost": {"credits": 150},
}


def _handler(task: dict[str, Any]) -> Any:
    """Create a task, then report `task` on every poll."""

    def handler(request: httpx.Request) -> httpx.Response:
        if request.method == "POST":
            return httpx.Response(200, json={"id": "task-1", "estimatedCost": {"credits": 150}})
        return httpx.Response(200, json=task)

    return handler


class FakeClock:
    """Stands in for the `time` / `anyio` modules in polling, so sleeping advances a fake clock."""

    def __init__(self, *, wall_clock_jump: float = 0.0) -> None:
        self.now: float = 0.0
        self.previous = 0.0
        self.wall_clock_jump = wall_clock_jump

    def monotonic(self) -> float:
        return self.now

    current_time = monotonic

    def time(self) -> float:
        # Simulate a system clock correction during the first poll.
        return self.now + (self.wall_clock_jump if self.now else 0.0)

    def sleep(self, seconds: float) -> None:
        self.previous = self.now
        self.now += seconds


class AsyncFakeClock(FakeClock):
    async def sleep(self, seconds: float) -> None:  # type: ignore[override]
        self.now += seconds


def _create_task(client: RunwayML) -> Any:
    return client.video_to_audio.create(duration=5, model="mirelo_sfx_2_0", video_uri="https://example.com/video.mp4")


@pytest.mark.parametrize("wall_clock_jump", [-120.0, 120.0])
@pytest.mark.parametrize("source", ["create", "retrieve", "workflow"])
def test_sync_timeout_ignores_wall_clock_changes(source: str, wall_clock_jump: float) -> None:
    clock = FakeClock(wall_clock_jump=wall_clock_jump)
    with RunwayML(
        api_key="test", http_client=httpx.Client(transport=httpx.MockTransport(_handler(RUNNING_TASK)))
    ) as client:
        if source == "create":
            response = _create_task(client)
        elif source == "retrieve":
            response = client.tasks.retrieve("task-1")
        else:
            response = client.workflow_invocations.retrieve("task-1")

        error = WorkflowInvocationTimeoutError if source == "workflow" else TaskTimeoutError
        with patch("runwayml.lib.polling.time", clock), pytest.raises(error):
            response.wait_for_task_output(timeout=30)

    # Stop on the first poll past the timeout, regardless of the random jitter.
    assert clock.previous <= 30 < clock.now


def test_waits_30_minutes_by_default() -> None:
    clock = FakeClock()
    with RunwayML(
        api_key="test", http_client=httpx.Client(transport=httpx.MockTransport(_handler(RUNNING_TASK)))
    ) as client:
        response = _create_task(client)
        with patch("runwayml.lib.polling.time", clock), pytest.raises(TaskTimeoutError):
            response.wait_for_task_output()

    # The old 10-minute default would have given up long before this.
    assert 30 * 60 < clock.now < 31 * 60


def test_error_says_task_is_still_running_and_how_to_retrieve_it() -> None:
    with RunwayML(
        api_key="test", http_client=httpx.Client(transport=httpx.MockTransport(_handler(RUNNING_TASK)))
    ) as client:
        response = _create_task(client)
        with patch("runwayml.lib.polling.time", FakeClock()), pytest.raises(TaskTimeoutError) as exc_info:
            response.wait_for_task_output(timeout=60)

    assert str(exc_info.value) == (
        "Stopped waiting for task task-1 after 1 minute, but it is still RUNNING (76% done) and will keep going. "
        "Retrieve it later with client.tasks.retrieve('task-1') instead of creating a new one, "
        "or pass a longer `timeout` to wait_for_task_output()."
    )
    assert exc_info.value.task_details.id == "task-1"


def test_cancelled_task_raises_immediately() -> None:
    # The sync client used to keep polling a CANCELLED task until the timeout.
    cancelled = {"id": "task-1", "createdAt": "2026-01-01T00:00:00Z", "status": "CANCELLED"}
    clock = FakeClock()
    with RunwayML(
        api_key="test", http_client=httpx.Client(transport=httpx.MockTransport(_handler(cancelled)))
    ) as client:
        response = _create_task(client)
        with patch("runwayml.lib.polling.time", clock), pytest.raises(TaskFailedError):
            response.wait_for_task_output()

    assert clock.now < 60


async def test_async_waits_30_minutes_by_default() -> None:
    clock = AsyncFakeClock()
    async with AsyncRunwayML(
        api_key="test", http_client=httpx.AsyncClient(transport=httpx.MockTransport(_handler(RUNNING_TASK)))
    ) as client:
        response = await client.video_to_audio.create(
            duration=5, model="mirelo_sfx_2_0", video_uri="https://example.com/video.mp4"
        )
        with patch("runwayml.lib.polling.anyio", clock), pytest.raises(TaskTimeoutError) as exc_info:
            await response.wait_for_task_output()

    assert 30 * 60 < clock.now < 31 * 60
    assert "after 30 minutes, but it is still RUNNING (76% done)" in str(exc_info.value)


def test_message_without_progress() -> None:
    details = type("Details", (), {"id": "task-2", "status": "PENDING"})()
    message = str(TaskTimeoutError(details, 30 * 60))  # type: ignore[arg-type]
    assert message.startswith("Stopped waiting for task task-2 after 30 minutes, but it is still PENDING and")
    assert "client.tasks.retrieve('task-2')" in message


def test_message_for_unexpected_status() -> None:
    details = type("Details", (), {"id": "task-3", "status": "UNKNOWN"})()
    assert str(TaskTimeoutError(details)) == "Stopped waiting for task task-3: unexpected status UNKNOWN."  # type: ignore[arg-type]


def test_workflow_invocation_message() -> None:
    details = type("Details", (), {"id": "inv-1", "status": "RUNNING", "progress": 0.5})()
    assert str(WorkflowInvocationTimeoutError(details, 90)) == (  # type: ignore[arg-type]
        "Stopped waiting for workflow invocation inv-1 after 1.5 minutes, but it is still RUNNING (50% done) "
        "and will keep going. Retrieve it later with client.workflow_invocations.retrieve('inv-1') "
        "instead of creating a new one, or pass a longer `timeout` to wait_for_task_output()."
    )
