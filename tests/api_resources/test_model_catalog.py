# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from runwayml import RunwayML, AsyncRunwayML
from tests.utils import assert_matches_type
from runwayml.types import ModelCatalogListResponse

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestModelCatalog:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_list(self, client: RunwayML) -> None:
        model_catalog = client.model_catalog.list()
        assert_matches_type(ModelCatalogListResponse, model_catalog, path=["response"])

    @parametrize
    def test_method_list_with_all_params(self, client: RunwayML) -> None:
        model_catalog = client.model_catalog.list(
            endpoint="x",
            include_price="true",
            include_schema="true",
            model="x",
        )
        assert_matches_type(ModelCatalogListResponse, model_catalog, path=["response"])

    @parametrize
    def test_raw_response_list(self, client: RunwayML) -> None:
        response = client.model_catalog.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        model_catalog = response.parse()
        assert_matches_type(ModelCatalogListResponse, model_catalog, path=["response"])

    @parametrize
    def test_streaming_response_list(self, client: RunwayML) -> None:
        with client.model_catalog.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            model_catalog = response.parse()
            assert_matches_type(ModelCatalogListResponse, model_catalog, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncModelCatalog:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_list(self, async_client: AsyncRunwayML) -> None:
        model_catalog = await async_client.model_catalog.list()
        assert_matches_type(ModelCatalogListResponse, model_catalog, path=["response"])

    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncRunwayML) -> None:
        model_catalog = await async_client.model_catalog.list(
            endpoint="x",
            include_price="true",
            include_schema="true",
            model="x",
        )
        assert_matches_type(ModelCatalogListResponse, model_catalog, path=["response"])

    @parametrize
    async def test_raw_response_list(self, async_client: AsyncRunwayML) -> None:
        response = await async_client.model_catalog.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Stainless-Lang") == "python"
        model_catalog = await response.parse()
        assert_matches_type(ModelCatalogListResponse, model_catalog, path=["response"])

    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncRunwayML) -> None:
        async with async_client.model_catalog.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Stainless-Lang") == "python"

            model_catalog = await response.parse()
            assert_matches_type(ModelCatalogListResponse, model_catalog, path=["response"])

        assert cast(Any, response.is_closed) is True
