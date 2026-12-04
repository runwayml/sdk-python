# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from runwayml import RunwayML, AsyncRunwayML
from tests.utils import assert_matches_type
from runwayml.types import TextToMeshCreateResponse

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestTextToMesh:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_create_overload_1(self, client: RunwayML) -> None:
        text_to_mesh = client.text_to_mesh.create(
            model="tripo3d_h3_1",
            prompt_text="x",
        )
        assert_matches_type(TextToMeshCreateResponse, text_to_mesh, path=["response"])

    @parametrize
    def test_method_create_with_all_params_overload_1(self, client: RunwayML) -> None:
        text_to_mesh = client.text_to_mesh.create(
            model="tripo3d_h3_1",
            prompt_text="x",
            auto_size=True,
            face_limit=1000,
            geometry_quality="standard",
            image_seed=-2147483648,
            model_seed=-2147483648,
            pbr=True,
            texture=True,
            texture_quality="standard",
            texture_seed=-2147483648,
        )
        assert_matches_type(TextToMeshCreateResponse, text_to_mesh, path=["response"])

    @parametrize
    def test_raw_response_create_overload_1(self, client: RunwayML) -> None:
        response = client.text_to_mesh.with_raw_response.create(
            model="tripo3d_h3_1",
            prompt_text="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        text_to_mesh = response.parse()
        assert_matches_type(TextToMeshCreateResponse, text_to_mesh, path=["response"])

    @parametrize
    def test_streaming_response_create_overload_1(self, client: RunwayML) -> None:
        with client.text_to_mesh.with_streaming_response.create(
            model="tripo3d_h3_1",
            prompt_text="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            text_to_mesh = response.parse()
            assert_matches_type(TextToMeshCreateResponse, text_to_mesh, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_create_overload_2(self, client: RunwayML) -> None:
        text_to_mesh = client.text_to_mesh.create(
            model="hunyuan_3d_3_1_pro",
            prompt_text="x",
        )
        assert_matches_type(TextToMeshCreateResponse, text_to_mesh, path=["response"])

    @parametrize
    def test_method_create_with_all_params_overload_2(self, client: RunwayML) -> None:
        text_to_mesh = client.text_to_mesh.create(
            model="hunyuan_3d_3_1_pro",
            prompt_text="x",
            enable_pbr=True,
            face_count=40000,
            generate_type="Normal",
        )
        assert_matches_type(TextToMeshCreateResponse, text_to_mesh, path=["response"])

    @parametrize
    def test_raw_response_create_overload_2(self, client: RunwayML) -> None:
        response = client.text_to_mesh.with_raw_response.create(
            model="hunyuan_3d_3_1_pro",
            prompt_text="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        text_to_mesh = response.parse()
        assert_matches_type(TextToMeshCreateResponse, text_to_mesh, path=["response"])

    @parametrize
    def test_streaming_response_create_overload_2(self, client: RunwayML) -> None:
        with client.text_to_mesh.with_streaming_response.create(
            model="hunyuan_3d_3_1_pro",
            prompt_text="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            text_to_mesh = response.parse()
            assert_matches_type(TextToMeshCreateResponse, text_to_mesh, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncTextToMesh:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_create_overload_1(self, async_client: AsyncRunwayML) -> None:
        text_to_mesh = await async_client.text_to_mesh.create(
            model="tripo3d_h3_1",
            prompt_text="x",
        )
        assert_matches_type(TextToMeshCreateResponse, text_to_mesh, path=["response"])

    @parametrize
    async def test_method_create_with_all_params_overload_1(self, async_client: AsyncRunwayML) -> None:
        text_to_mesh = await async_client.text_to_mesh.create(
            model="tripo3d_h3_1",
            prompt_text="x",
            auto_size=True,
            face_limit=1000,
            geometry_quality="standard",
            image_seed=-2147483648,
            model_seed=-2147483648,
            pbr=True,
            texture=True,
            texture_quality="standard",
            texture_seed=-2147483648,
        )
        assert_matches_type(TextToMeshCreateResponse, text_to_mesh, path=["response"])

    @parametrize
    async def test_raw_response_create_overload_1(self, async_client: AsyncRunwayML) -> None:
        response = await async_client.text_to_mesh.with_raw_response.create(
            model="tripo3d_h3_1",
            prompt_text="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        text_to_mesh = await response.parse()
        assert_matches_type(TextToMeshCreateResponse, text_to_mesh, path=["response"])

    @parametrize
    async def test_streaming_response_create_overload_1(self, async_client: AsyncRunwayML) -> None:
        async with async_client.text_to_mesh.with_streaming_response.create(
            model="tripo3d_h3_1",
            prompt_text="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            text_to_mesh = await response.parse()
            assert_matches_type(TextToMeshCreateResponse, text_to_mesh, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_create_overload_2(self, async_client: AsyncRunwayML) -> None:
        text_to_mesh = await async_client.text_to_mesh.create(
            model="hunyuan_3d_3_1_pro",
            prompt_text="x",
        )
        assert_matches_type(TextToMeshCreateResponse, text_to_mesh, path=["response"])

    @parametrize
    async def test_method_create_with_all_params_overload_2(self, async_client: AsyncRunwayML) -> None:
        text_to_mesh = await async_client.text_to_mesh.create(
            model="hunyuan_3d_3_1_pro",
            prompt_text="x",
            enable_pbr=True,
            face_count=40000,
            generate_type="Normal",
        )
        assert_matches_type(TextToMeshCreateResponse, text_to_mesh, path=["response"])

    @parametrize
    async def test_raw_response_create_overload_2(self, async_client: AsyncRunwayML) -> None:
        response = await async_client.text_to_mesh.with_raw_response.create(
            model="hunyuan_3d_3_1_pro",
            prompt_text="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        text_to_mesh = await response.parse()
        assert_matches_type(TextToMeshCreateResponse, text_to_mesh, path=["response"])

    @parametrize
    async def test_streaming_response_create_overload_2(self, async_client: AsyncRunwayML) -> None:
        async with async_client.text_to_mesh.with_streaming_response.create(
            model="hunyuan_3d_3_1_pro",
            prompt_text="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            text_to_mesh = await response.parse()
            assert_matches_type(TextToMeshCreateResponse, text_to_mesh, path=["response"])

        assert cast(Any, response.is_closed) is True
