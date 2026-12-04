# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from runwayml import RunwayML, AsyncRunwayML
from tests.utils import assert_matches_type
from runwayml.types.generate import MeshCreateResponse

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestMesh:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_create(self, client: RunwayML) -> None:
        mesh = client.generate.mesh.create(
            config_id="n6_",
            input={"prompt_text": "x"},
        )
        assert_matches_type(MeshCreateResponse, mesh, path=["response"])

    @parametrize
    def test_method_create_with_all_params(self, client: RunwayML) -> None:
        mesh = client.generate.mesh.create(
            config_id="n6_",
            input={
                "prompt_text": "x",
                "auto_size": True,
                "face_limit": 1000,
                "geometry_quality": "standard",
                "image_seed": -2147483648,
                "model_seed": -2147483648,
                "orientation": "default",
                "pbr": True,
                "reference_images": {},
                "texture": True,
                "texture_alignment": "original_image",
                "texture_quality": "standard",
                "texture_seed": -2147483648,
            },
        )
        assert_matches_type(MeshCreateResponse, mesh, path=["response"])

    @parametrize
    def test_raw_response_create(self, client: RunwayML) -> None:
        response = client.generate.mesh.with_raw_response.create(
            config_id="n6_",
            input={"prompt_text": "x"},
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        mesh = response.parse()
        assert_matches_type(MeshCreateResponse, mesh, path=["response"])

    @parametrize
    def test_streaming_response_create(self, client: RunwayML) -> None:
        with client.generate.mesh.with_streaming_response.create(
            config_id="n6_",
            input={"prompt_text": "x"},
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            mesh = response.parse()
            assert_matches_type(MeshCreateResponse, mesh, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncMesh:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_create(self, async_client: AsyncRunwayML) -> None:
        mesh = await async_client.generate.mesh.create(
            config_id="n6_",
            input={"prompt_text": "x"},
        )
        assert_matches_type(MeshCreateResponse, mesh, path=["response"])

    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncRunwayML) -> None:
        mesh = await async_client.generate.mesh.create(
            config_id="n6_",
            input={
                "prompt_text": "x",
                "auto_size": True,
                "face_limit": 1000,
                "geometry_quality": "standard",
                "image_seed": -2147483648,
                "model_seed": -2147483648,
                "orientation": "default",
                "pbr": True,
                "reference_images": {},
                "texture": True,
                "texture_alignment": "original_image",
                "texture_quality": "standard",
                "texture_seed": -2147483648,
            },
        )
        assert_matches_type(MeshCreateResponse, mesh, path=["response"])

    @parametrize
    async def test_raw_response_create(self, async_client: AsyncRunwayML) -> None:
        response = await async_client.generate.mesh.with_raw_response.create(
            config_id="n6_",
            input={"prompt_text": "x"},
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        mesh = await response.parse()
        assert_matches_type(MeshCreateResponse, mesh, path=["response"])

    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncRunwayML) -> None:
        async with async_client.generate.mesh.with_streaming_response.create(
            config_id="n6_",
            input={"prompt_text": "x"},
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            mesh = await response.parse()
            assert_matches_type(MeshCreateResponse, mesh, path=["response"])

        assert cast(Any, response.is_closed) is True
