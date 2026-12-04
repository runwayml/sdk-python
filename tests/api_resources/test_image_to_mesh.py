# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from runwayml import RunwayML, AsyncRunwayML
from tests.utils import assert_matches_type
from runwayml.types import ImageToMeshCreateResponse

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestImageToMesh:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_create_overload_1(self, client: RunwayML) -> None:
        image_to_mesh = client.image_to_mesh.create(
            model="tripo3d_h3_1",
            reference_images=[{"uri": "https://example.com/image.jpg"}],
        )
        assert_matches_type(ImageToMeshCreateResponse, image_to_mesh, path=["response"])

    @parametrize
    def test_method_create_with_all_params_overload_1(self, client: RunwayML) -> None:
        image_to_mesh = client.image_to_mesh.create(
            model="tripo3d_h3_1",
            reference_images=[
                {
                    "uri": "https://example.com/image.jpg",
                    "type": "front",
                }
            ],
            auto_size=True,
            face_limit=1000,
            geometry_quality="standard",
            model_seed=-2147483648,
            orientation="default",
            pbr=True,
            texture=True,
            texture_alignment="original_image",
            texture_quality="standard",
            texture_seed=-2147483648,
        )
        assert_matches_type(ImageToMeshCreateResponse, image_to_mesh, path=["response"])

    @parametrize
    def test_raw_response_create_overload_1(self, client: RunwayML) -> None:
        response = client.image_to_mesh.with_raw_response.create(
            model="tripo3d_h3_1",
            reference_images=[{"uri": "https://example.com/image.jpg"}],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        image_to_mesh = response.parse()
        assert_matches_type(ImageToMeshCreateResponse, image_to_mesh, path=["response"])

    @parametrize
    def test_streaming_response_create_overload_1(self, client: RunwayML) -> None:
        with client.image_to_mesh.with_streaming_response.create(
            model="tripo3d_h3_1",
            reference_images=[{"uri": "https://example.com/image.jpg"}],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            image_to_mesh = response.parse()
            assert_matches_type(ImageToMeshCreateResponse, image_to_mesh, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_create_overload_2(self, client: RunwayML) -> None:
        image_to_mesh = client.image_to_mesh.create(
            model="hunyuan_3d_3_1_pro",
            reference_images=[{"uri": "https://example.com/image.jpg"}],
        )
        assert_matches_type(ImageToMeshCreateResponse, image_to_mesh, path=["response"])

    @parametrize
    def test_method_create_with_all_params_overload_2(self, client: RunwayML) -> None:
        image_to_mesh = client.image_to_mesh.create(
            model="hunyuan_3d_3_1_pro",
            reference_images=[
                {
                    "uri": "https://example.com/image.jpg",
                    "type": "front",
                }
            ],
            enable_pbr=True,
            face_count=40000,
            generate_type="Normal",
        )
        assert_matches_type(ImageToMeshCreateResponse, image_to_mesh, path=["response"])

    @parametrize
    def test_raw_response_create_overload_2(self, client: RunwayML) -> None:
        response = client.image_to_mesh.with_raw_response.create(
            model="hunyuan_3d_3_1_pro",
            reference_images=[{"uri": "https://example.com/image.jpg"}],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        image_to_mesh = response.parse()
        assert_matches_type(ImageToMeshCreateResponse, image_to_mesh, path=["response"])

    @parametrize
    def test_streaming_response_create_overload_2(self, client: RunwayML) -> None:
        with client.image_to_mesh.with_streaming_response.create(
            model="hunyuan_3d_3_1_pro",
            reference_images=[{"uri": "https://example.com/image.jpg"}],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            image_to_mesh = response.parse()
            assert_matches_type(ImageToMeshCreateResponse, image_to_mesh, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_create_overload_3(self, client: RunwayML) -> None:
        image_to_mesh = client.image_to_mesh.create(
            image_uri="https://example.com/image.jpg",
            model="trellis_2",
        )
        assert_matches_type(ImageToMeshCreateResponse, image_to_mesh, path=["response"])

    @parametrize
    def test_method_create_with_all_params_overload_3(self, client: RunwayML) -> None:
        image_to_mesh = client.image_to_mesh.create(
            image_uri="https://example.com/image.jpg",
            model="trellis_2",
            decimation_target=5000,
            remesh=True,
            resolution=512,
            seed=-9007199254740991,
            texture_size=1024,
        )
        assert_matches_type(ImageToMeshCreateResponse, image_to_mesh, path=["response"])

    @parametrize
    def test_raw_response_create_overload_3(self, client: RunwayML) -> None:
        response = client.image_to_mesh.with_raw_response.create(
            image_uri="https://example.com/image.jpg",
            model="trellis_2",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        image_to_mesh = response.parse()
        assert_matches_type(ImageToMeshCreateResponse, image_to_mesh, path=["response"])

    @parametrize
    def test_streaming_response_create_overload_3(self, client: RunwayML) -> None:
        with client.image_to_mesh.with_streaming_response.create(
            image_uri="https://example.com/image.jpg",
            model="trellis_2",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            image_to_mesh = response.parse()
            assert_matches_type(ImageToMeshCreateResponse, image_to_mesh, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncImageToMesh:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_create_overload_1(self, async_client: AsyncRunwayML) -> None:
        image_to_mesh = await async_client.image_to_mesh.create(
            model="tripo3d_h3_1",
            reference_images=[{"uri": "https://example.com/image.jpg"}],
        )
        assert_matches_type(ImageToMeshCreateResponse, image_to_mesh, path=["response"])

    @parametrize
    async def test_method_create_with_all_params_overload_1(self, async_client: AsyncRunwayML) -> None:
        image_to_mesh = await async_client.image_to_mesh.create(
            model="tripo3d_h3_1",
            reference_images=[
                {
                    "uri": "https://example.com/image.jpg",
                    "type": "front",
                }
            ],
            auto_size=True,
            face_limit=1000,
            geometry_quality="standard",
            model_seed=-2147483648,
            orientation="default",
            pbr=True,
            texture=True,
            texture_alignment="original_image",
            texture_quality="standard",
            texture_seed=-2147483648,
        )
        assert_matches_type(ImageToMeshCreateResponse, image_to_mesh, path=["response"])

    @parametrize
    async def test_raw_response_create_overload_1(self, async_client: AsyncRunwayML) -> None:
        response = await async_client.image_to_mesh.with_raw_response.create(
            model="tripo3d_h3_1",
            reference_images=[{"uri": "https://example.com/image.jpg"}],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        image_to_mesh = await response.parse()
        assert_matches_type(ImageToMeshCreateResponse, image_to_mesh, path=["response"])

    @parametrize
    async def test_streaming_response_create_overload_1(self, async_client: AsyncRunwayML) -> None:
        async with async_client.image_to_mesh.with_streaming_response.create(
            model="tripo3d_h3_1",
            reference_images=[{"uri": "https://example.com/image.jpg"}],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            image_to_mesh = await response.parse()
            assert_matches_type(ImageToMeshCreateResponse, image_to_mesh, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_create_overload_2(self, async_client: AsyncRunwayML) -> None:
        image_to_mesh = await async_client.image_to_mesh.create(
            model="hunyuan_3d_3_1_pro",
            reference_images=[{"uri": "https://example.com/image.jpg"}],
        )
        assert_matches_type(ImageToMeshCreateResponse, image_to_mesh, path=["response"])

    @parametrize
    async def test_method_create_with_all_params_overload_2(self, async_client: AsyncRunwayML) -> None:
        image_to_mesh = await async_client.image_to_mesh.create(
            model="hunyuan_3d_3_1_pro",
            reference_images=[
                {
                    "uri": "https://example.com/image.jpg",
                    "type": "front",
                }
            ],
            enable_pbr=True,
            face_count=40000,
            generate_type="Normal",
        )
        assert_matches_type(ImageToMeshCreateResponse, image_to_mesh, path=["response"])

    @parametrize
    async def test_raw_response_create_overload_2(self, async_client: AsyncRunwayML) -> None:
        response = await async_client.image_to_mesh.with_raw_response.create(
            model="hunyuan_3d_3_1_pro",
            reference_images=[{"uri": "https://example.com/image.jpg"}],
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        image_to_mesh = await response.parse()
        assert_matches_type(ImageToMeshCreateResponse, image_to_mesh, path=["response"])

    @parametrize
    async def test_streaming_response_create_overload_2(self, async_client: AsyncRunwayML) -> None:
        async with async_client.image_to_mesh.with_streaming_response.create(
            model="hunyuan_3d_3_1_pro",
            reference_images=[{"uri": "https://example.com/image.jpg"}],
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            image_to_mesh = await response.parse()
            assert_matches_type(ImageToMeshCreateResponse, image_to_mesh, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_create_overload_3(self, async_client: AsyncRunwayML) -> None:
        image_to_mesh = await async_client.image_to_mesh.create(
            image_uri="https://example.com/image.jpg",
            model="trellis_2",
        )
        assert_matches_type(ImageToMeshCreateResponse, image_to_mesh, path=["response"])

    @parametrize
    async def test_method_create_with_all_params_overload_3(self, async_client: AsyncRunwayML) -> None:
        image_to_mesh = await async_client.image_to_mesh.create(
            image_uri="https://example.com/image.jpg",
            model="trellis_2",
            decimation_target=5000,
            remesh=True,
            resolution=512,
            seed=-9007199254740991,
            texture_size=1024,
        )
        assert_matches_type(ImageToMeshCreateResponse, image_to_mesh, path=["response"])

    @parametrize
    async def test_raw_response_create_overload_3(self, async_client: AsyncRunwayML) -> None:
        response = await async_client.image_to_mesh.with_raw_response.create(
            image_uri="https://example.com/image.jpg",
            model="trellis_2",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        image_to_mesh = await response.parse()
        assert_matches_type(ImageToMeshCreateResponse, image_to_mesh, path=["response"])

    @parametrize
    async def test_streaming_response_create_overload_3(self, async_client: AsyncRunwayML) -> None:
        async with async_client.image_to_mesh.with_streaming_response.create(
            image_uri="https://example.com/image.jpg",
            model="trellis_2",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            image_to_mesh = await response.parse()
            assert_matches_type(ImageToMeshCreateResponse, image_to_mesh, path=["response"])

        assert cast(Any, response.is_closed) is True
