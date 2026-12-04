# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Type, cast

import httpx

from ..._types import Body, Query, Headers, NotGiven, not_given
from ..._utils import maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ...lib.polling import (
    AwaitableTaskResponseMixin,
    AsyncAwaitableTaskResponseMixin,
    create_waitable_resource,
    create_async_waitable_resource,
)
from ..._base_client import make_request_options
from ...types.generate import mesh_create_params
from ...types.generate.mesh_create_response import MeshCreateResponse

__all__ = [
    "MeshResource",
    "AsyncMeshResource",
    "WaitableMeshCreateResponse",
    "AsyncWaitableMeshCreateResponse",
]


class WaitableMeshCreateResponse(MeshCreateResponse, AwaitableTaskResponseMixin): ...


class AsyncWaitableMeshCreateResponse(MeshCreateResponse, AsyncAwaitableTaskResponseMixin): ...


class MeshResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> MeshResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/runwayml/sdk-python#accessing-raw-response-data-eg-headers
        """
        return MeshResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> MeshResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/runwayml/sdk-python#with_streaming_response
        """
        return MeshResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        config_id: str,
        input: mesh_create_params.Input,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> WaitableMeshCreateResponse:
        """
        Generate a GLB mesh using a saved Model Router config.

        Args:
          config_id: The slug of a saved Model Router config to route this request with.

          input: Generate a GLB mesh from either text or views of the same object, not both.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/v1/generate/mesh",
            body=maybe_transform(
                {
                    "config_id": config_id,
                    "input": input,
                },
                mesh_create_params.MeshCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=cast(
                Type[WaitableMeshCreateResponse],
                create_waitable_resource(WaitableMeshCreateResponse, self._client),
            ),
        )


class AsyncMeshResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncMeshResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/runwayml/sdk-python#accessing-raw-response-data-eg-headers
        """
        return AsyncMeshResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncMeshResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/runwayml/sdk-python#with_streaming_response
        """
        return AsyncMeshResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        config_id: str,
        input: mesh_create_params.Input,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncWaitableMeshCreateResponse:
        """
        Generate a GLB mesh using a saved Model Router config.

        Args:
          config_id: The slug of a saved Model Router config to route this request with.

          input: Generate a GLB mesh from either text or views of the same object, not both.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/v1/generate/mesh",
            body=await async_maybe_transform(
                {
                    "config_id": config_id,
                    "input": input,
                },
                mesh_create_params.MeshCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=cast(
                Type[AsyncWaitableMeshCreateResponse],
                create_async_waitable_resource(AsyncWaitableMeshCreateResponse, self._client),
            ),
        )


class MeshResourceWithRawResponse:
    def __init__(self, mesh: MeshResource) -> None:
        self._mesh = mesh

        self.create = to_raw_response_wrapper(
            mesh.create,
        )


class AsyncMeshResourceWithRawResponse:
    def __init__(self, mesh: AsyncMeshResource) -> None:
        self._mesh = mesh

        self.create = async_to_raw_response_wrapper(
            mesh.create,
        )


class MeshResourceWithStreamingResponse:
    def __init__(self, mesh: MeshResource) -> None:
        self._mesh = mesh

        self.create = to_streamed_response_wrapper(
            mesh.create,
        )


class AsyncMeshResourceWithStreamingResponse:
    def __init__(self, mesh: AsyncMeshResource) -> None:
        self._mesh = mesh

        self.create = async_to_streamed_response_wrapper(
            mesh.create,
        )
