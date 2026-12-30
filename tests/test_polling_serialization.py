from __future__ import annotations

import json
from typing import Any
from unittest.mock import patch

import httpx
import pytest

from runwayml import RunwayML, AsyncRunwayML, TaskFailedError, WorkflowInvocationFailedError

_CASES = [("tasks", "task-1"), ("tasks", "partial"), ("workflow_invocations", "inv-1")]


def _handler(request: httpx.Request) -> httpx.Response:
    job_id = request.url.path.rsplit("/", 1)[-1]
    data: dict[str, object] = {
        "id": job_id,
        "createdAt": "2026-01-01T00:00:00Z",
        "status": "CANCELLED",
        "extraField": 1,
    }
    # Omitting cost on a partial task exercises the SDK's non-validating fallback.
    if job_id == "task-1":
        data["cost"] = {"credits": 0}
    return httpx.Response(200, json=data)


def _check_serialization(response: Any) -> None:
    assert "wait_for_task_output" not in response.to_dict()
    assert json.loads(response.to_json())["extraField"] == 1
    assert json.loads(response.model_dump_json())["id"] == response.id


@pytest.mark.parametrize(("resource", "job_id"), _CASES)
def test_waitable_response_serialization(resource: str, job_id: str) -> None:
    with RunwayML(api_key="test", http_client=httpx.Client(transport=httpx.MockTransport(_handler))) as client:
        result = getattr(client, resource).retrieve(job_id)
        _check_serialization(result)
        error = TaskFailedError if resource == "tasks" else WorkflowInvocationFailedError
        with patch("runwayml.lib.polling.time.sleep"), pytest.raises(error):
            result.wait_for_task_output()


@pytest.mark.parametrize(("resource", "job_id"), _CASES)
async def test_async_waitable_response_serialization(resource: str, job_id: str) -> None:
    async with AsyncRunwayML(
        api_key="test", http_client=httpx.AsyncClient(transport=httpx.MockTransport(_handler))
    ) as client:
        result = await getattr(client, resource).retrieve(job_id)
        _check_serialization(result)
        error = TaskFailedError if resource == "tasks" else WorkflowInvocationFailedError
        with patch("runwayml.lib.polling.anyio.sleep"), pytest.raises(error):
            await result.wait_for_task_output()
