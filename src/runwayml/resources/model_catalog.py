# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal

import httpx

from ..types import model_catalog_list_params
from .._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from .._utils import maybe_transform, async_maybe_transform
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from .._base_client import make_request_options
from ..types.model_catalog_list_response import ModelCatalogListResponse

__all__ = ["ModelCatalogResource", "AsyncModelCatalogResource"]


class ModelCatalogResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> ModelCatalogResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/runwayml/sdk-python#accessing-raw-response-data-eg-headers
        """
        return ModelCatalogResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> ModelCatalogResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/runwayml/sdk-python#with_streaming_response
        """
        return ModelCatalogResourceWithStreamingResponse(self)

    def list(
        self,
        *,
        endpoint: str | Omit = omit,
        include_price: Literal["true", "false"] | Omit = omit,
        include_schema: Literal["true", "false"] | Omit = omit,
        model: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ModelCatalogListResponse:
        """
        List the endpoints and `model` values the organization associated with the API
        key has access to, grouped by model. An entry is `available` when model
        admission, the check a request makes on its `model` value before reading the
        body, accepts that value on that endpoint for the organization now, and `gated`
        with a reason when admission refuses it for a workspace policy or because the
        task it runs has been retired. A `model` value admission refuses for any other
        reason, such as no access or a release that has not reached the organization,
        has no entry. Deprecated and retired `model` values have no entry, and a request
        for a retired one is refused with a sunset error. A `model` value not yet
        announced has an entry only when admission accepts it, listed in
        `ungroupedEntries` and never `gated`. Checks that depend on the caller, the
        request or the moment run afterwards, at submission, and refuse with their own
        errors: the caller's region, the organization's country lock, daily task limits,
        credits, and provider outages.

        Args:
          endpoint: Filter entries to a single generation endpoint path (for example
              `/v1/text_to_image`). Returns 400 if the endpoint is unknown.

          include_price: When `true`, include advertised credit pricing (`price`) for each `available`
              advertised entry.

          include_schema: When `true`, include a draft-2020-12 JSON Schema (`inputSchema`) for each
              `available` advertised entry. Covers static request shape; submit-time asset,
              cross-field, and policy checks still apply.

          model: Filter entries to a single `model` request name (for example `gen4_image`).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/v1/model_catalog",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "endpoint": endpoint,
                        "include_price": include_price,
                        "include_schema": include_schema,
                        "model": model,
                    },
                    model_catalog_list_params.ModelCatalogListParams,
                ),
            ),
            cast_to=ModelCatalogListResponse,
        )


class AsyncModelCatalogResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncModelCatalogResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/runwayml/sdk-python#accessing-raw-response-data-eg-headers
        """
        return AsyncModelCatalogResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncModelCatalogResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/runwayml/sdk-python#with_streaming_response
        """
        return AsyncModelCatalogResourceWithStreamingResponse(self)

    async def list(
        self,
        *,
        endpoint: str | Omit = omit,
        include_price: Literal["true", "false"] | Omit = omit,
        include_schema: Literal["true", "false"] | Omit = omit,
        model: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ModelCatalogListResponse:
        """
        List the endpoints and `model` values the organization associated with the API
        key has access to, grouped by model. An entry is `available` when model
        admission, the check a request makes on its `model` value before reading the
        body, accepts that value on that endpoint for the organization now, and `gated`
        with a reason when admission refuses it for a workspace policy or because the
        task it runs has been retired. A `model` value admission refuses for any other
        reason, such as no access or a release that has not reached the organization,
        has no entry. Deprecated and retired `model` values have no entry, and a request
        for a retired one is refused with a sunset error. A `model` value not yet
        announced has an entry only when admission accepts it, listed in
        `ungroupedEntries` and never `gated`. Checks that depend on the caller, the
        request or the moment run afterwards, at submission, and refuse with their own
        errors: the caller's region, the organization's country lock, daily task limits,
        credits, and provider outages.

        Args:
          endpoint: Filter entries to a single generation endpoint path (for example
              `/v1/text_to_image`). Returns 400 if the endpoint is unknown.

          include_price: When `true`, include advertised credit pricing (`price`) for each `available`
              advertised entry.

          include_schema: When `true`, include a draft-2020-12 JSON Schema (`inputSchema`) for each
              `available` advertised entry. Covers static request shape; submit-time asset,
              cross-field, and policy checks still apply.

          model: Filter entries to a single `model` request name (for example `gen4_image`).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/v1/model_catalog",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "endpoint": endpoint,
                        "include_price": include_price,
                        "include_schema": include_schema,
                        "model": model,
                    },
                    model_catalog_list_params.ModelCatalogListParams,
                ),
            ),
            cast_to=ModelCatalogListResponse,
        )


class ModelCatalogResourceWithRawResponse:
    def __init__(self, model_catalog: ModelCatalogResource) -> None:
        self._model_catalog = model_catalog

        self.list = to_raw_response_wrapper(
            model_catalog.list,
        )


class AsyncModelCatalogResourceWithRawResponse:
    def __init__(self, model_catalog: AsyncModelCatalogResource) -> None:
        self._model_catalog = model_catalog

        self.list = async_to_raw_response_wrapper(
            model_catalog.list,
        )


class ModelCatalogResourceWithStreamingResponse:
    def __init__(self, model_catalog: ModelCatalogResource) -> None:
        self._model_catalog = model_catalog

        self.list = to_streamed_response_wrapper(
            model_catalog.list,
        )


class AsyncModelCatalogResourceWithStreamingResponse:
    def __init__(self, model_catalog: AsyncModelCatalogResource) -> None:
        self._model_catalog = model_catalog

        self.list = async_to_streamed_response_wrapper(
            model_catalog.list,
        )
