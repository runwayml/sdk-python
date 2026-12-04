# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Type, Iterable, cast
from typing_extensions import Literal, overload

import httpx

from ..types import image_to_mesh_create_params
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
from ..types.image_to_mesh_create_response import ImageToMeshCreateResponse

__all__ = [
    "ImageToMeshResource",
    "AsyncImageToMeshResource",
    "WaitableImageToMeshCreateResponse",
    "AsyncWaitableImageToMeshCreateResponse",
]


class WaitableImageToMeshCreateResponse(ImageToMeshCreateResponse, AwaitableTaskResponseMixin): ...


class AsyncWaitableImageToMeshCreateResponse(ImageToMeshCreateResponse, AsyncAwaitableTaskResponseMixin): ...


class ImageToMeshResource(SyncAPIResource):
    """These endpoints all kick off tasks to create generations."""

    @cached_property
    def with_raw_response(self) -> ImageToMeshResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/runwayml/sdk-python#accessing-raw-response-data-eg-headers
        """
        return ImageToMeshResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> ImageToMeshResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/runwayml/sdk-python#with_streaming_response
        """
        return ImageToMeshResourceWithStreamingResponse(self)

    @overload
    def create(
        self,
        *,
        model: Literal["tripo3d_h3_1"],
        reference_images: Iterable[image_to_mesh_create_params.Tripo3dH3_1ReferenceImage],
        auto_size: bool | Omit = omit,
        face_limit: int | Omit = omit,
        geometry_quality: Literal["standard", "detailed"] | Omit = omit,
        model_seed: int | Omit = omit,
        orientation: Literal["default", "align_image"] | Omit = omit,
        pbr: bool | Omit = omit,
        texture: bool | Omit = omit,
        texture_alignment: Literal["original_image", "geometry"] | Omit = omit,
        texture_quality: Literal["standard", "detailed"] | Omit = omit,
        texture_seed: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> WaitableImageToMeshCreateResponse:
        """
        Generate a GLB mesh from one image or ordered views of the same object.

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
        reference_images: Iterable[image_to_mesh_create_params.Hunyuan3d3_1ProReferenceImage],
        enable_pbr: bool | Omit = omit,
        face_count: int | Omit = omit,
        generate_type: Literal["Normal", "Geometry"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> WaitableImageToMeshCreateResponse:
        """
        Generate a GLB mesh from one image or ordered views of the same object.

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

    @overload
    def create(
        self,
        *,
        image_uri: str,
        model: Literal["trellis_2"],
        decimation_target: int | Omit = omit,
        remesh: bool | Omit = omit,
        resolution: Literal[512, 1024, 1536] | Omit = omit,
        seed: int | Omit = omit,
        texture_size: Literal[1024, 2048, 4096] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> WaitableImageToMeshCreateResponse:
        """
        Generate a GLB mesh from one image or ordered views of the same object.

        Args:
          image_uri: A HTTPS URL, Runway upload URI, or base64 data URI (e.g.
              `data:image/png;base64,...`, up to 5MB) containing an encoded image. See
              [our docs](/assets/inputs#images) on image inputs for more information.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @required_args(["model", "reference_images"], ["image_uri", "model"])
    def create(
        self,
        *,
        model: Literal["tripo3d_h3_1"] | Literal["hunyuan_3d_3_1_pro"] | Literal["trellis_2"],
        reference_images: Iterable[image_to_mesh_create_params.Tripo3dH3_1ReferenceImage]
        | Iterable[image_to_mesh_create_params.Hunyuan3d3_1ProReferenceImage]
        | Omit = omit,
        auto_size: bool | Omit = omit,
        face_limit: int | Omit = omit,
        geometry_quality: Literal["standard", "detailed"] | Omit = omit,
        model_seed: int | Omit = omit,
        orientation: Literal["default", "align_image"] | Omit = omit,
        pbr: bool | Omit = omit,
        texture: bool | Omit = omit,
        texture_alignment: Literal["original_image", "geometry"] | Omit = omit,
        texture_quality: Literal["standard", "detailed"] | Omit = omit,
        texture_seed: int | Omit = omit,
        enable_pbr: bool | Omit = omit,
        face_count: int | Omit = omit,
        generate_type: Literal["Normal", "Geometry"] | Omit = omit,
        image_uri: str | Omit = omit,
        decimation_target: int | Omit = omit,
        remesh: bool | Omit = omit,
        resolution: Literal[512, 1024, 1536] | Omit = omit,
        seed: int | Omit = omit,
        texture_size: Literal[1024, 2048, 4096] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> WaitableImageToMeshCreateResponse:
        return self._post(
            "/v1/image_to_mesh",
            body=maybe_transform(
                {
                    "model": model,
                    "reference_images": reference_images,
                    "auto_size": auto_size,
                    "face_limit": face_limit,
                    "geometry_quality": geometry_quality,
                    "model_seed": model_seed,
                    "orientation": orientation,
                    "pbr": pbr,
                    "texture": texture,
                    "texture_alignment": texture_alignment,
                    "texture_quality": texture_quality,
                    "texture_seed": texture_seed,
                    "enable_pbr": enable_pbr,
                    "face_count": face_count,
                    "generate_type": generate_type,
                    "image_uri": image_uri,
                    "decimation_target": decimation_target,
                    "remesh": remesh,
                    "resolution": resolution,
                    "seed": seed,
                    "texture_size": texture_size,
                },
                image_to_mesh_create_params.ImageToMeshCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=cast(
                Type[WaitableImageToMeshCreateResponse],
                create_waitable_resource(WaitableImageToMeshCreateResponse, self._client),
            ),
        )


class AsyncImageToMeshResource(AsyncAPIResource):
    """These endpoints all kick off tasks to create generations."""

    @cached_property
    def with_raw_response(self) -> AsyncImageToMeshResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/runwayml/sdk-python#accessing-raw-response-data-eg-headers
        """
        return AsyncImageToMeshResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncImageToMeshResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/runwayml/sdk-python#with_streaming_response
        """
        return AsyncImageToMeshResourceWithStreamingResponse(self)

    @overload
    async def create(
        self,
        *,
        model: Literal["tripo3d_h3_1"],
        reference_images: Iterable[image_to_mesh_create_params.Tripo3dH3_1ReferenceImage],
        auto_size: bool | Omit = omit,
        face_limit: int | Omit = omit,
        geometry_quality: Literal["standard", "detailed"] | Omit = omit,
        model_seed: int | Omit = omit,
        orientation: Literal["default", "align_image"] | Omit = omit,
        pbr: bool | Omit = omit,
        texture: bool | Omit = omit,
        texture_alignment: Literal["original_image", "geometry"] | Omit = omit,
        texture_quality: Literal["standard", "detailed"] | Omit = omit,
        texture_seed: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncWaitableImageToMeshCreateResponse:
        """
        Generate a GLB mesh from one image or ordered views of the same object.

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
        reference_images: Iterable[image_to_mesh_create_params.Hunyuan3d3_1ProReferenceImage],
        enable_pbr: bool | Omit = omit,
        face_count: int | Omit = omit,
        generate_type: Literal["Normal", "Geometry"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncWaitableImageToMeshCreateResponse:
        """
        Generate a GLB mesh from one image or ordered views of the same object.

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

    @overload
    async def create(
        self,
        *,
        image_uri: str,
        model: Literal["trellis_2"],
        decimation_target: int | Omit = omit,
        remesh: bool | Omit = omit,
        resolution: Literal[512, 1024, 1536] | Omit = omit,
        seed: int | Omit = omit,
        texture_size: Literal[1024, 2048, 4096] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncWaitableImageToMeshCreateResponse:
        """
        Generate a GLB mesh from one image or ordered views of the same object.

        Args:
          image_uri: A HTTPS URL, Runway upload URI, or base64 data URI (e.g.
              `data:image/png;base64,...`, up to 5MB) containing an encoded image. See
              [our docs](/assets/inputs#images) on image inputs for more information.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @required_args(["model", "reference_images"], ["image_uri", "model"])
    async def create(
        self,
        *,
        model: Literal["tripo3d_h3_1"] | Literal["hunyuan_3d_3_1_pro"] | Literal["trellis_2"],
        reference_images: Iterable[image_to_mesh_create_params.Tripo3dH3_1ReferenceImage]
        | Iterable[image_to_mesh_create_params.Hunyuan3d3_1ProReferenceImage]
        | Omit = omit,
        auto_size: bool | Omit = omit,
        face_limit: int | Omit = omit,
        geometry_quality: Literal["standard", "detailed"] | Omit = omit,
        model_seed: int | Omit = omit,
        orientation: Literal["default", "align_image"] | Omit = omit,
        pbr: bool | Omit = omit,
        texture: bool | Omit = omit,
        texture_alignment: Literal["original_image", "geometry"] | Omit = omit,
        texture_quality: Literal["standard", "detailed"] | Omit = omit,
        texture_seed: int | Omit = omit,
        enable_pbr: bool | Omit = omit,
        face_count: int | Omit = omit,
        generate_type: Literal["Normal", "Geometry"] | Omit = omit,
        image_uri: str | Omit = omit,
        decimation_target: int | Omit = omit,
        remesh: bool | Omit = omit,
        resolution: Literal[512, 1024, 1536] | Omit = omit,
        seed: int | Omit = omit,
        texture_size: Literal[1024, 2048, 4096] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncWaitableImageToMeshCreateResponse:
        return await self._post(
            "/v1/image_to_mesh",
            body=await async_maybe_transform(
                {
                    "model": model,
                    "reference_images": reference_images,
                    "auto_size": auto_size,
                    "face_limit": face_limit,
                    "geometry_quality": geometry_quality,
                    "model_seed": model_seed,
                    "orientation": orientation,
                    "pbr": pbr,
                    "texture": texture,
                    "texture_alignment": texture_alignment,
                    "texture_quality": texture_quality,
                    "texture_seed": texture_seed,
                    "enable_pbr": enable_pbr,
                    "face_count": face_count,
                    "generate_type": generate_type,
                    "image_uri": image_uri,
                    "decimation_target": decimation_target,
                    "remesh": remesh,
                    "resolution": resolution,
                    "seed": seed,
                    "texture_size": texture_size,
                },
                image_to_mesh_create_params.ImageToMeshCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=cast(
                Type[AsyncWaitableImageToMeshCreateResponse],
                create_async_waitable_resource(AsyncWaitableImageToMeshCreateResponse, self._client),
            ),
        )


class ImageToMeshResourceWithRawResponse:
    def __init__(self, image_to_mesh: ImageToMeshResource) -> None:
        self._image_to_mesh = image_to_mesh

        self.create = to_raw_response_wrapper(
            image_to_mesh.create,
        )


class AsyncImageToMeshResourceWithRawResponse:
    def __init__(self, image_to_mesh: AsyncImageToMeshResource) -> None:
        self._image_to_mesh = image_to_mesh

        self.create = async_to_raw_response_wrapper(
            image_to_mesh.create,
        )


class ImageToMeshResourceWithStreamingResponse:
    def __init__(self, image_to_mesh: ImageToMeshResource) -> None:
        self._image_to_mesh = image_to_mesh

        self.create = to_streamed_response_wrapper(
            image_to_mesh.create,
        )


class AsyncImageToMeshResourceWithStreamingResponse:
    def __init__(self, image_to_mesh: AsyncImageToMeshResource) -> None:
        self._image_to_mesh = image_to_mesh

        self.create = async_to_streamed_response_wrapper(
            image_to_mesh.create,
        )
