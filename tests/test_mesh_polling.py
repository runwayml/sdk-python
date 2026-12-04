from __future__ import annotations

import json
from typing import Any, Callable
from unittest.mock import AsyncMock, patch

import httpx
import pytest

from runwayml import RunwayML, AsyncRunwayML

ROUTING = {
    "configId": "mesh-default",
    "estimatedCost": {"credits": 20},
    "model": "tripo3d_h3_1",
    "provider": "tripo",
    "resolvedInput": {"outputFormat": "glb"},
    "resolvedSettings": {"optimizeFor": "quality", "priceCeiling": None},
}

# path, kwargs, expected request body, create response
CASES: dict[str, tuple[str, dict[str, Any], dict[str, Any], dict[str, Any]]] = {
    "text_to_mesh": (
        "/v1/text_to_mesh",
        {"model": "tripo3d_h3_1", "prompt_text": "A wooden chair", "texture": True},
        {"model": "tripo3d_h3_1", "promptText": "A wooden chair", "texture": True},
        {"id": "task-1", "estimatedCost": {"credits": 20}},
    ),
    "image_to_mesh": (
        "/v1/image_to_mesh",
        {"model": "trellis_2", "image_uri": "https://example.com/chair.png"},
        {"model": "trellis_2", "imageUri": "https://example.com/chair.png"},
        {"id": "task-1", "estimatedCost": {"credits": 20}},
    ),
    "generate.mesh": (
        "/v1/generate/mesh",
        {"config_id": "mesh-default", "input": {"prompt_text": "A wooden chair"}},
        {"configId": "mesh-default", "input": {"promptText": "A wooden chair"}},
        {"id": "task-1", "routing": ROUTING},
    ),
}

TASK = {
    "id": "task-1",
    "createdAt": "2026-01-01T00:00:00Z",
    "status": "SUCCEEDED",
    "output": ["https://example.com/output.glb"],
}


def _handler(
    created: dict[str, Any], paths: list[str], bodies: list[object]
) -> Callable[[httpx.Request], httpx.Response]:
    def handler(request: httpx.Request) -> httpx.Response:
        paths.append(request.url.path)
        if request.method == "POST":
            bodies.append(json.loads(request.read()))
            return httpx.Response(200, json=created)
        return httpx.Response(200, json=TASK)

    return handler


def _resource(client: Any, name: str) -> Any:
    if name == "generate.mesh":
        return client.generate.mesh
    return getattr(client, name)


def _assert_created(name: str, response: Any) -> None:
    if name == "generate.mesh":
        assert response.routing.config_id == "mesh-default"
        assert response.routing.estimated_cost.credits == 20
    else:
        assert response.estimated_cost.credits == 20


@pytest.mark.parametrize("name", list(CASES))
def test_mesh_resources_wait_for_created_task(name: str) -> None:
    path, kwargs, expected_body, created = CASES[name]
    paths: list[str] = []
    bodies: list[object] = []

    transport = httpx.MockTransport(_handler(created, paths, bodies))
    with RunwayML(api_key="test", http_client=httpx.Client(transport=transport)) as client:
        response = _resource(client, name).create(**kwargs)
        _assert_created(name, response)
        with patch("runwayml.lib.polling.time.sleep"):
            result = response.wait_for_task_output()
        assert result.status == "SUCCEEDED"
        assert result.output == ["https://example.com/output.glb"]
    assert paths == [path, "/v1/tasks/task-1"]
    assert bodies == [expected_body]


@pytest.mark.parametrize("name", list(CASES))
async def test_async_mesh_resources_wait_for_created_task(name: str) -> None:
    path, kwargs, expected_body, created = CASES[name]
    paths: list[str] = []
    bodies: list[object] = []

    transport = httpx.MockTransport(_handler(created, paths, bodies))
    async with AsyncRunwayML(api_key="test", http_client=httpx.AsyncClient(transport=transport)) as client:
        response = await _resource(client, name).create(**kwargs)
        _assert_created(name, response)
        with patch("runwayml.lib.polling.anyio.sleep", new_callable=AsyncMock):
            result = await response.wait_for_task_output()
        assert result.status == "SUCCEEDED"
        assert result.output == ["https://example.com/output.glb"]
    assert paths == [path, "/v1/tasks/task-1"]
    assert bodies == [expected_body]
