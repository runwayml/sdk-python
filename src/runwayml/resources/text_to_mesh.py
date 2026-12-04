# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Type, cast
from typing_extensions import Literal, overload

import httpx

from ..types import text_to_mesh_create_params
from .._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from .._utils import required_args, maybe_transform, async_maybe_transform
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..lib.polling import (
    AwaitableTaskResponseMixin,
    AsyncAwaitableTaskResponseMixin,
    create_waitable_resource,
    create_async_waitable_resource,
)
from .._base_client import make_request_options
from ..types.text_to_mesh_create_response import TextToMeshCreateResponse

__all__ = [
    "TextToMeshResource",
    "AsyncTextToMeshResource",
    "WaitableTextToMeshCreateResponse",
    "AsyncWaitableTextToMeshCreateResponse",
]


class WaitableTextToMeshCreateResponse(TextToMeshCreateResponse, AwaitableTaskResponseMixin): ...


class AsyncWaitableTextToMeshCreateResponse(TextToMeshCreateResponse, AsyncAwaitableTaskResponseMixin): ...


class TextToMeshResource(SyncAPIResource):
    """These endpoints all kick off tasks to create generations."""

    @cached_property
    def with_raw_response(self) -> TextToMeshResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/runwayml/sdk-python#accessing-raw-response-data-eg-headers
        """
        return TextToMeshResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> TextToMeshResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/runwayml/sdk-python#with_streaming_response
        """
        return TextToMeshResourceWithStreamingResponse(self)

    @overload
    def create(
        self,
        *,
        model: Literal["tripo3d_h3_1"],
        prompt_text: str,
        auto_size: bool | Omit = omit,
        face_limit: int | Omit = omit,
        geometry_quality: Literal["standard", "detailed"] | Omit = omit,
        image_seed: int | Omit = omit,
        model_seed: int | Omit = omit,
        pbr: bool | Omit = omit,
        texture: bool | Omit = omit,
        texture_quality: Literal["standard", "detailed"] | Omit = omit,
        texture_seed: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> WaitableTextToMeshCreateResponse:
        """
        Generate a GLB mesh from a text description.

        Args:
          auto_size: Estimate the physical size of the object.

          face_limit: The maximum number of faces in the generated mesh.

          pbr: Generate physically based materials for the mesh.

          texture: Generate textures for the mesh. PBR also enables textures.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @overload
    def create(
        self,
        *,
        model: Literal["hunyuan_3d_3_1_pro"],
        prompt_text: str,
        enable_pbr: bool | Omit = omit,
        face_count: int | Omit = omit,
        generate_type: Literal["Normal", "Geometry"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> WaitableTextToMeshCreateResponse:
        """
        Generate a GLB mesh from a text description.

        Args:
          enable_pbr: Generate physically based materials for a textured model.

          face_count: The target number of faces in the generated mesh.

          generate_type: Generate a textured model or geometry without textures.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @required_args(["model", "prompt_text"])
    def create(
        self,
        *,
        model: Literal["tripo3d_h3_1"] | Literal["hunyuan_3d_3_1_pro"],
        prompt_text: str,
        auto_size: bool | Omit = omit,
        face_limit: int | Omit = omit,
        geometry_quality: Literal["standard", "detailed"] | Omit = omit,
        image_seed: int | Omit = omit,
        model_seed: int | Omit = omit,
        pbr: bool | Omit = omit,
        texture: bool | Omit = omit,
        texture_quality: Literal["standard", "detailed"] | Omit = omit,
        texture_seed: int | Omit = omit,
        enable_pbr: bool | Omit = omit,
        face_count: int | Omit = omit,
        generate_type: Literal["Normal", "Geometry"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> WaitableTextToMeshCreateResponse:
        return self._post(
            "/v1/text_to_mesh",
            body=maybe_transform(
                {
                    "model": model,
                    "prompt_text": prompt_text,
                    "auto_size": auto_size,
                    "face_limit": face_limit,
                    "geometry_quality": geometry_quality,
                    "image_seed": image_seed,
                    "model_seed": model_seed,
                    "pbr": pbr,
                    "texture": texture,
                    "texture_quality": texture_quality,
                    "texture_seed": texture_seed,
                    "enable_pbr": enable_pbr,
                    "face_count": face_count,
                    "generate_type": generate_type,
                },
                text_to_mesh_create_params.TextToMeshCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=cast(
                Type[WaitableTextToMeshCreateResponse],
                create_waitable_resource(WaitableTextToMeshCreateResponse, self._client),
            ),
        )


class AsyncTextToMeshResource(AsyncAPIResource):
    """These endpoints all kick off tasks to create generations."""

    @cached_property
    def with_raw_response(self) -> AsyncTextToMeshResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/runwayml/sdk-python#accessing-raw-response-data-eg-headers
        """
        return AsyncTextToMeshResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncTextToMeshResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/runwayml/sdk-python#with_streaming_response
        """
        return AsyncTextToMeshResourceWithStreamingResponse(self)

    @overload
    async def create(
        self,
        *,
        model: Literal["tripo3d_h3_1"],
        prompt_text: str,
        auto_size: bool | Omit = omit,
        face_limit: int | Omit = omit,
        geometry_quality: Literal["standard", "detailed"] | Omit = omit,
        image_seed: int | Omit = omit,
        model_seed: int | Omit = omit,
        pbr: bool | Omit = omit,
        texture: bool | Omit = omit,
        texture_quality: Literal["standard", "detailed"] | Omit = omit,
        texture_seed: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncWaitableTextToMeshCreateResponse:
        """
        Generate a GLB mesh from a text description.

        Args:
          auto_size: Estimate the physical size of the object.

          face_limit: The maximum number of faces in the generated mesh.

          pbr: Generate physically based materials for the mesh.

          texture: Generate textures for the mesh. PBR also enables textures.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @overload
    async def create(
        self,
        *,
        model: Literal["hunyuan_3d_3_1_pro"],
        prompt_text: str,
        enable_pbr: bool | Omit = omit,
        face_count: int | Omit = omit,
        generate_type: Literal["Normal", "Geometry"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncWaitableTextToMeshCreateResponse:
        """
        Generate a GLB mesh from a text description.

        Args:
          enable_pbr: Generate physically based materials for a textured model.

          face_count: The target number of faces in the generated mesh.

          generate_type: Generate a textured model or geometry without textures.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @required_args(["model", "prompt_text"])
    async def create(
        self,
        *,
        model: Literal["tripo3d_h3_1"] | Literal["hunyuan_3d_3_1_pro"],
        prompt_text: str,
        auto_size: bool | Omit = omit,
        face_limit: int | Omit = omit,
        geometry_quality: Literal["standard", "detailed"] | Omit = omit,
        image_seed: int | Omit = omit,
        model_seed: int | Omit = omit,
        pbr: bool | Omit = omit,
        texture: bool | Omit = omit,
        texture_quality: Literal["standard", "detailed"] | Omit = omit,
        texture_seed: int | Omit = omit,
        enable_pbr: bool | Omit = omit,
        face_count: int | Omit = omit,
        generate_type: Literal["Normal", "Geometry"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncWaitableTextToMeshCreateResponse:
        return await self._post(
            "/v1/text_to_mesh",
            body=await async_maybe_transform(
                {
                    "model": model,
                    "prompt_text": prompt_text,
                    "auto_size": auto_size,
                    "face_limit": face_limit,
                    "geometry_quality": geometry_quality,
                    "image_seed": image_seed,
                    "model_seed": model_seed,
                    "pbr": pbr,
                    "texture": texture,
                    "texture_quality": texture_quality,
                    "texture_seed": texture_seed,
                    "enable_pbr": enable_pbr,
                    "face_count": face_count,
                    "generate_type": generate_type,
                },
                text_to_mesh_create_params.TextToMeshCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=cast(
                Type[AsyncWaitableTextToMeshCreateResponse],
                create_async_waitable_resource(AsyncWaitableTextToMeshCreateResponse, self._client),
            ),
        )


class TextToMeshResourceWithRawResponse:
    def __init__(self, text_to_mesh: TextToMeshResource) -> None:
        self._text_to_mesh = text_to_mesh

        self.create = to_raw_response_wrapper(
            text_to_mesh.create,
        )


class AsyncTextToMeshResourceWithRawResponse:
    def __init__(self, text_to_mesh: AsyncTextToMeshResource) -> None:
        self._text_to_mesh = text_to_mesh

        self.create = async_to_raw_response_wrapper(
            text_to_mesh.create,
        )


class TextToMeshResourceWithStreamingResponse:
    def __init__(self, text_to_mesh: TextToMeshResource) -> None:
        self._text_to_mesh = text_to_mesh

        self.create = to_streamed_response_wrapper(
            text_to_mesh.create,
        )


class AsyncTextToMeshResourceWithStreamingResponse:
    def __init__(self, text_to_mesh: AsyncTextToMeshResource) -> None:
        self._text_to_mesh = text_to_mesh

        self.create = async_to_streamed_response_wrapper(
            text_to_mesh.create,
        )
