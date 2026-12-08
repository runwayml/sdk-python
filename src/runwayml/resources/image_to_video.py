# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union, Iterable
from typing_extensions import Literal, overload

import httpx

from ..types import image_to_video_create_params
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
    NewTaskCreatedResponse,
    AsyncNewTaskCreatedResponse,
    create_waitable_resource,
    create_async_waitable_resource,
)
from .._base_client import make_request_options
from ..types.image_to_video_create_response import ImageToVideoCreateResponse

__all__ = ["ImageToVideoResource", "AsyncImageToVideoResource"]


class ImageToVideoResource(SyncAPIResource):
    """These endpoints all kick off tasks to create generations."""

    @cached_property
    def with_raw_response(self) -> ImageToVideoResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/runwayml/sdk-python#accessing-raw-response-data-eg-headers
        """
        return ImageToVideoResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> ImageToVideoResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/runwayml/sdk-python#with_streaming_response
        """
        return ImageToVideoResourceWithStreamingResponse(self)

    @overload
    def create(
        self,
        *,
        duration: int,
        model: Literal["gen4.5"],
        prompt_image: Union[str, Iterable[image_to_video_create_params.Gen4_5PromptImagePromptImage]],
        prompt_text: str,
        ratio: Literal["1280:720", "720:1280", "1104:832", "960:960", "832:1104", "1584:672"],
        content_moderation: image_to_video_create_params.Gen4_5ContentModeration | Omit = omit,
        output_format: Literal[
            "mp4",
            "prores",
            "png_sequence",
            "hdr10",
            "hlg",
            "sdr_rec709_10bit",
            "hdr_pq_12bit_master",
            "hdr_prores",
            "hdr_png_sequence",
            "hdr_exr_sequence",
            "hdr_exr_acescg_sequence_1_3",
            "hdr_exr_acescg_sequence_2_0",
        ]
        | Omit = omit,
        prores_profile: Literal["422", "4444", "422 Proxy", "422 LT", "422 HQ", "4444 XQ"] | Omit = omit,
        seed: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from an image.

        Args:
          duration: The number of seconds of duration for the output video. Must be an integer from
              2 to 10.

          prompt_image: A HTTPS URL, Runway upload URI, or base64 data URI (e.g.
              `data:image/png;base64,...`, up to 5MB) containing an encoded image. See
              [our docs](/assets/inputs#images) on image inputs for more information.

          prompt_text: A non-empty string up to 1000 characters (measured in UTF-16 code units). This
              should describe in detail what should appear in the output.

          ratio: The resolution of the output video.

          content_moderation: Settings that affect the behavior of the content moderation system.

          output_format: The container/encoding of the output. `mp4` (default) returns an H.264 .mp4.
              `prores` returns a ProRes .mov. `png_sequence` returns a .zip of PNG frames
              (plus a separate .wav artifact when the output has audio). `hdr10` (HEVC Main
              10, BT.2020 + PQ) and `hlg` (HEVC Main 10, BT.2020 + HLG) return true-HDR 10-bit
              .mp4s; `sdr_rec709_10bit` returns a 10-bit Rec.709 HEVC .mp4 for SDR grading
              pipelines; `hdr_pq_12bit_master` returns a 12-bit 4:4:4 BT.2020 + PQ HEVC .mov
              with measured HDR10 content-light metadata for mastering; `hdr_prores` returns a
              BT.2020 + PQ ProRes .mov editorial mezzanine, whose tier is selectable with
              `proresProfile` (`422`, `422 HQ`, or `4444`; defaults to `422 HQ`);
              `hdr_png_sequence` returns a .zip of 16-bit PNG frames carrying the PQ signal
              losslessly (plus a colorimetry.json sidecar and a separate .wav when the output
              has audio); `hdr_exr_sequence` returns a .zip of half-float OpenEXR frames
              carrying the HDR signal as linear BT.2020 display light, 1.0 = 100 nits (plus a
              colorimetry.json sidecar and a separate .wav when the output has audio);
              `hdr_exr_acescg_sequence_1_3` returns the same delivery as scene-referred ACEScg
              (inverted through the ACES 1.3 Output Transform), reading correctly with the
              stock `ACES - ACEScg` input transform in ACES-configured pipelines, with VFX
              sequence frame naming (frame.0001.exr). Non-mp4 formats incur an additional
              per-second credit surcharge: 5 credits per second for `prores` and
              `png_sequence`, and 20 credits per second for every 10-bit and deeper profile
              (including the 12-bit, 16-bit, and EXR ones), rising to 40 credits per second
              when the output is larger than 4 megapixels — that includes 1440p (2560x1440 is
              under the line, but anything larger crosses it) up through 4K.

          prores_profile: The ProRes profile to use. Only valid when `outputFormat` is `prores` or
              `hdr_prores`. For `prores`, any profile is accepted and the default is `4444`.
              For `hdr_prores`, only `422`, `422 HQ` and `4444` are available and the default
              is `422 HQ` — `422 Proxy` and `422 LT` quantize too heavily to hold the HDR
              gradients, and 12-bit output is served by `hdr_pq_12bit_master` instead of
              `4444 XQ`.

          seed: If unspecified, a random number is chosen. Varying the seed integer is a way to
              get different results for the same other request parameters. Using the same seed
              integer for an identical request will produce similar results.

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
        model: Literal["gen4_turbo"],
        prompt_image: Union[str, Iterable[image_to_video_create_params.Gen4TurboPromptImagePromptImage]],
        ratio: Literal["1280:720", "720:1280", "1104:832", "832:1104", "960:960", "1584:672"],
        content_moderation: image_to_video_create_params.Gen4TurboContentModeration | Omit = omit,
        duration: int | Omit = omit,
        prompt_text: str | Omit = omit,
        seed: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from an image.

        Args:
          prompt_image: A HTTPS URL, Runway upload URI, or base64 data URI (e.g.
              `data:image/png;base64,...`, up to 5MB) containing an encoded image. See
              [our docs](/assets/inputs#images) on image inputs for more information.

          ratio: The resolution of the output video.

          content_moderation: Settings that affect the behavior of the content moderation system.

          duration: The number of seconds of duration for the output video.

          prompt_text: A non-empty string up to 1000 characters (measured in UTF-16 code units). This
              should describe in detail what should appear in the output.

          seed: If unspecified, a random number is chosen. Varying the seed integer is a way to
              get different results for the same other request parameters. Using the same seed
              integer for an identical request will produce similar results.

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
        model: Literal["veo3.1"],
        prompt_image: Union[str, Iterable[image_to_video_create_params.Veo3_1PromptImagePromptImage]],
        ratio: Literal["1280:720", "720:1280", "1080:1920", "1920:1080"],
        audio: bool | Omit = omit,
        duration: Literal[4, 6, 8] | Omit = omit,
        negative_prompt: str | Omit = omit,
        prompt_text: str | Omit = omit,
        seed: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from an image.

        Args:
          prompt_image: You may specify an image to use as the first frame of the output video, or an
              array with a first frame and optionally a last frame. This model does not
              support generating with only a last frame.

          ratio: The resolution of the output video.

          audio: Whether to generate audio for the video. Audio inclusion affects pricing.

          duration: The number of seconds of duration for the output video.

          negative_prompt: Text describing what should not appear in the output video.

          prompt_text: A non-empty string up to 1000 characters (measured in UTF-16 code units). This
              should describe in detail what should appear in the output.

          seed: If unspecified, a random number is chosen. Varying the seed integer is a way to
              get different results for the same other request parameters. Using the same seed
              integer for an identical request will produce similar results.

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
        model: Literal["veo3.1_fast"],
        prompt_image: Union[str, Iterable[image_to_video_create_params.Veo3_1FastPromptImagePromptImage]],
        ratio: Literal["1280:720", "720:1280", "1080:1920", "1920:1080"],
        audio: bool | Omit = omit,
        duration: Literal[4, 6, 8] | Omit = omit,
        negative_prompt: str | Omit = omit,
        prompt_text: str | Omit = omit,
        seed: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from an image.

        Args:
          prompt_image: You may specify an image to use as the first frame of the output video, or an
              array with a first frame and optionally a last frame. This model does not
              support generating with only a last frame.

          ratio: The resolution of the output video.

          audio: Whether to generate audio for the video. Audio inclusion affects pricing.

          duration: The number of seconds of duration for the output video.

          negative_prompt: Text describing what should not appear in the output video.

          prompt_text: A non-empty string up to 1000 characters (measured in UTF-16 code units). This
              should describe in detail what should appear in the output.

          seed: If unspecified, a random number is chosen. Varying the seed integer is a way to
              get different results for the same other request parameters. Using the same seed
              integer for an identical request will produce similar results.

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
        model: Literal["klingO3_4k"],
        prompt_image: Union[str, Iterable[image_to_video_create_params.KlingO3_4kPromptImagePromptImage]],
        audio: bool | Omit = omit,
        duration: int | Omit = omit,
        prompt_text: str | Omit = omit,
        provider_settings: image_to_video_create_params.KlingO3_4kProviderSettings | Omit = omit,
        ratio: Literal["3840:2160", "2160:3840", "2880:2880"] | Omit = omit,
        references: Union[str, Iterable[image_to_video_create_params.KlingO3_4kReferencesReferenceImage]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from an image.

        Args:
          prompt_image: You may specify an image to use as the first frame of the output video, or an
              array with a first frame and optionally a last frame. When both keyframes are
              provided, output aspect ratio follows the first frame. See
              [image inputs](/assets/inputs#images) for file size limits.

          audio: Whether to generate audio for the video.

          duration: The number of seconds of duration for the output video.

          prompt_text: A text prompt describing what should appear in the output video.

          provider_settings: Provider-specific settings for multishot video generation.

          ratio: The resolution of the output video.

          references: An optional array of reference images (up to 7). See
              [our docs](/assets/inputs#images) on image inputs for more information.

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
        model: Literal["hailuo3"],
        prompt_image: Union[str, Iterable[object]],
        prompt_text: str,
        duration: int | Omit = omit,
        ratio: Literal["adaptive", "21:9", "16:9", "4:3", "1:1", "3:4", "9:16"] | Omit = omit,
        reference_audio: Iterable[image_to_video_create_params.Hailuo3ReferenceAudio] | Omit = omit,
        resolution: Literal["768p", "2k", "768P", "2K"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from an image.

        Args:
          prompt_image: An image or array of images. Use position `first`/`last` for keyframe mode, or
              omit position for reference images. The two modes cannot be mixed.

          prompt_text: A non-empty text prompt describing what should appear in the output.

          duration: The number of seconds of duration for the output video.

          ratio: The aspect ratio of the output video. Use adaptive only when image or video
              references are provided; text-only requests require a concrete ratio.

          reference_audio: An optional array of audio references. Audio references require a text prompt,
              and the total combined duration must not exceed 15 seconds.

          resolution: The output resolution. Hailuo 3.0 supports 768p and 2k.

              - `768P` - Deprecated: Use "768p" instead.
              - `2K` - Deprecated: Use "2k" instead.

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
        model: Literal["kling3.0_4k"],
        prompt_image: Union[str, Iterable[image_to_video_create_params.Kling3_0_4kPromptImagePromptImage]],
        audio: bool | Omit = omit,
        cfg_scale: float | Omit = omit,
        duration: int | Omit = omit,
        prompt_text: str | Omit = omit,
        provider_settings: image_to_video_create_params.Kling3_0_4kProviderSettings | Omit = omit,
        ratio: Literal["3840:2160", "2160:3840", "2880:2880"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from an image.

        Args:
          prompt_image: You may specify an image to use as the first frame of the output video, or an
              array with a first frame and optionally a last frame. When both keyframes are
              provided, output aspect ratio follows the first frame. See
              [image inputs](/assets/inputs#images) for file size limits.

          audio: Whether to generate audio for the video.

          cfg_scale: Creativity/freedom scale for generation. 0 gives the model maximum creative
              freedom, 1 makes it follow the prompt most strictly. Defaults to 0.5.

          duration: The number of seconds of duration for the output video.

          prompt_text: A text prompt describing what should appear in the output video.

          provider_settings: Provider-specific settings for multishot video generation.

          ratio: The resolution of the output video.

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
        model: Literal["happyhorse_1_0"],
        prompt_image: Union[str, Iterable[image_to_video_create_params.Happyhorse1_0PromptImagePromptImage]],
        duration: int | Omit = omit,
        prompt_text: str | Omit = omit,
        resolution: Literal["720p", "1080p", "720P", "1080P"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from an image.

        Args:
          prompt_image: A HTTPS URL, Runway upload URI, or base64 data URI (e.g.
              `data:image/png;base64,...`, up to 5MB) containing an encoded image. See
              [our docs](/assets/inputs#images) on image inputs for more information.

          duration: The number of seconds of duration for the output video.

          prompt_text: A string up to 2500 characters (measured in UTF-16 code units) describing motion
              or changes in the output video.

          resolution: Output quality tier. Output aspect ratio follows the input image.

              - `720P` - Deprecated: Use "720p" instead.
              - `1080P` - Deprecated: Use "1080p" instead.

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
        model: Literal["kling2.5_turbo_pro"],
        prompt_image: Union[str, Iterable[image_to_video_create_params.Kling2_5TurboProPromptImagePromptImage]],
        prompt_text: str,
        cfg_scale: float | Omit = omit,
        duration: Literal[5, 10] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from an image.

        Args:
          prompt_image: Image for the first frame of the output video, or an array with first and
              optionally last frames. Output aspect ratio follows the input image; `ratio` is
              not supported on image-to-video. See [image inputs](/assets/inputs#images) for
              file size limits.

          prompt_text: A text prompt describing what should appear in the output video.

          cfg_scale: Creativity/freedom scale for generation. 0 gives the model maximum creative
              freedom, 1 makes it follow the prompt most strictly. Defaults to 0.5.

          duration: The duration of the output video in seconds. Defaults to 5.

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
        model: Literal["kling3.0_pro"],
        prompt_image: Union[str, Iterable[image_to_video_create_params.Kling3_0ProPromptImagePromptImage]],
        audio: bool | Omit = omit,
        cfg_scale: float | Omit = omit,
        duration: int | Omit = omit,
        prompt_text: str | Omit = omit,
        provider_settings: image_to_video_create_params.Kling3_0ProProviderSettings | Omit = omit,
        ratio: Literal["1920:1080", "1080:1920", "1440:1440"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from an image.

        Args:
          prompt_image: You may specify an image to use as the first frame of the output video, or an
              array with a first frame and optionally a last frame. When both keyframes are
              provided, output aspect ratio follows the first frame. See
              [image inputs](/assets/inputs#images) for file size limits.

          audio: Whether to generate audio for the video.

          cfg_scale: Creativity/freedom scale for generation. 0 gives the model maximum creative
              freedom, 1 makes it follow the prompt most strictly. Defaults to 0.5.

          duration: The number of seconds of duration for the output video.

          prompt_text: A text prompt describing what should appear in the output video.

          provider_settings: Provider-specific settings for multishot video generation.

          ratio: The resolution of the output video.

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
        model: Literal["kling3.0_standard"],
        prompt_image: Union[str, Iterable[image_to_video_create_params.Kling3_0StandardPromptImagePromptImage]],
        audio: bool | Omit = omit,
        cfg_scale: float | Omit = omit,
        duration: int | Omit = omit,
        prompt_text: str | Omit = omit,
        provider_settings: image_to_video_create_params.Kling3_0StandardProviderSettings | Omit = omit,
        ratio: Literal["1280:720", "720:1280", "960:960"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from an image.

        Args:
          prompt_image: You may specify an image to use as the first frame of the output video, or an
              array with a first frame and optionally a last frame. When both keyframes are
              provided, output aspect ratio follows the first frame. See
              [image inputs](/assets/inputs#images) for file size limits.

          audio: Whether to generate audio for the video.

          cfg_scale: Creativity/freedom scale for generation. 0 gives the model maximum creative
              freedom, 1 makes it follow the prompt most strictly. Defaults to 0.5.

          duration: The number of seconds of duration for the output video.

          prompt_text: A text prompt describing what should appear in the output video.

          provider_settings: Provider-specific settings for multishot video generation.

          ratio: The resolution of the output video.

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
        model: Literal["klingO3_pro"],
        prompt_image: Union[str, Iterable[image_to_video_create_params.KlingO3ProPromptImagePromptImage]],
        audio: bool | Omit = omit,
        duration: int | Omit = omit,
        prompt_text: str | Omit = omit,
        provider_settings: image_to_video_create_params.KlingO3ProProviderSettings | Omit = omit,
        ratio: Literal["1920:1080", "1080:1920", "1440:1440"] | Omit = omit,
        references: Union[str, Iterable[image_to_video_create_params.KlingO3ProReferencesReferenceImage]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from an image.

        Args:
          prompt_image: You may specify an image to use as the first frame of the output video, or an
              array with a first frame and optionally a last frame. When both keyframes are
              provided, output aspect ratio follows the first frame. See
              [image inputs](/assets/inputs#images) for file size limits.

          audio: Whether to generate audio for the video.

          duration: The number of seconds of duration for the output video.

          prompt_text: A text prompt describing what should appear in the output video.

          provider_settings: Provider-specific settings for multishot video generation.

          ratio: The resolution of the output video.

          references: An optional array of reference images (up to 7). See
              [our docs](/assets/inputs#images) on image inputs for more information.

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
        model: Literal["klingO3_standard"],
        prompt_image: Union[str, Iterable[image_to_video_create_params.KlingO3StandardPromptImagePromptImage]],
        audio: bool | Omit = omit,
        duration: int | Omit = omit,
        prompt_text: str | Omit = omit,
        provider_settings: image_to_video_create_params.KlingO3StandardProviderSettings | Omit = omit,
        ratio: Literal["1280:720", "720:1280", "960:960"] | Omit = omit,
        references: Union[str, Iterable[image_to_video_create_params.KlingO3StandardReferencesReferenceImage]]
        | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from an image.

        Args:
          prompt_image: You may specify an image to use as the first frame of the output video, or an
              array with a first frame and optionally a last frame. When both keyframes are
              provided, output aspect ratio follows the first frame. See
              [image inputs](/assets/inputs#images) for file size limits.

          audio: Whether to generate audio for the video.

          duration: The number of seconds of duration for the output video.

          prompt_text: A text prompt describing what should appear in the output video.

          provider_settings: Provider-specific settings for multishot video generation.

          ratio: The resolution of the output video.

          references: An optional array of reference images (up to 7). See
              [our docs](/assets/inputs#images) on image inputs for more information.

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
        model: Literal["seedance2"],
        prompt_image: Union[str, Iterable[image_to_video_create_params.Seedance2PromptImagePromptImage]],
        audio: bool | Omit = omit,
        bitrate: Literal["standard", "high"] | Omit = omit,
        duration: Union[int, Literal["auto"]] | Omit = omit,
        prompt_text: str | Omit = omit,
        ratio: Literal[
            "992:432",
            "864:496",
            "752:560",
            "640:640",
            "560:752",
            "496:864",
            "1470:630",
            "1280:720",
            "1112:834",
            "960:960",
            "834:1112",
            "720:1280",
            "2206:946",
            "1920:1080",
            "1664:1248",
            "1440:1440",
            "1248:1664",
            "1080:1920",
            "3840:1646",
            "3840:2160",
            "3840:2880",
            "3840:3840",
            "2880:3840",
            "2160:3840",
        ]
        | Omit = omit,
        reference_audio: Iterable[image_to_video_create_params.Seedance2ReferenceAudio] | Omit = omit,
        seed: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from an image.

        Args:
          prompt_image: An image or array of images. Use position `first`/`last` for keyframe mode, or
              omit position for reference images. The two modes cannot be mixed.

          audio: Whether to generate audio for the video.

          bitrate: Bitrate of the output video. `high` keeps more detail with fewer compression
              artifacts, at a larger file size. Defaults to `standard`.

          duration: Seconds of video to generate, or `auto` to let the model choose. `auto` is
              billed at the variant maximum up front; unused credits are refunded after the
              generation finishes.

          prompt_text: An optional text prompt up to 10000 characters describing what should appear in
              the output.

          ratio: The resolution of the output video.

          reference_audio: An optional array of audio references. The total combined duration must not
              exceed 15 seconds.

          seed: If unspecified, a random number is chosen. Varying the seed integer is a way to
              get different results for the same other request parameters. Using the same seed
              integer for an identical request will produce similar results.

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
        model: Literal["seedance2_fast"],
        prompt_image: Union[str, Iterable[image_to_video_create_params.Seedance2FastPromptImagePromptImage]],
        audio: bool | Omit = omit,
        bitrate: Literal["standard", "high"] | Omit = omit,
        duration: Union[int, Literal["auto"]] | Omit = omit,
        prompt_text: str | Omit = omit,
        ratio: Literal[
            "992:432",
            "864:496",
            "752:560",
            "640:640",
            "560:752",
            "496:864",
            "1470:630",
            "1280:720",
            "1112:834",
            "960:960",
            "834:1112",
            "720:1280",
        ]
        | Omit = omit,
        reference_audio: Iterable[image_to_video_create_params.Seedance2FastReferenceAudio] | Omit = omit,
        seed: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from an image.

        Args:
          prompt_image: An image or array of images. Use position `first`/`last` for keyframe mode, or
              omit position for reference images. The two modes cannot be mixed.

          audio: Whether to generate audio for the video.

          bitrate: Bitrate of the output video. `high` keeps more detail with fewer compression
              artifacts, at a larger file size. Defaults to `standard`.

          duration: Seconds of video to generate, or `auto` to let the model choose. `auto` is
              billed at the variant maximum up front; unused credits are refunded after the
              generation finishes.

          prompt_text: An optional text prompt up to 10000 characters describing what should appear in
              the output.

          ratio: The resolution of the output video. Seedance 2.0 Fast supports 480p and 720p
              only.

          reference_audio: An optional array of audio references. The total combined duration must not
              exceed 15 seconds.

          seed: If unspecified, a random number is chosen. Varying the seed integer is a way to
              get different results for the same other request parameters. Using the same seed
              integer for an identical request will produce similar results.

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
        model: Literal["seedance2_mini"],
        prompt_image: Union[str, Iterable[image_to_video_create_params.Seedance2MiniPromptImagePromptImage]],
        audio: bool | Omit = omit,
        bitrate: Literal["standard", "high"] | Omit = omit,
        duration: Union[int, Literal["auto"]] | Omit = omit,
        prompt_text: str | Omit = omit,
        ratio: Literal[
            "992:432",
            "864:496",
            "752:560",
            "640:640",
            "560:752",
            "496:864",
            "1470:630",
            "1280:720",
            "1112:834",
            "960:960",
            "834:1112",
            "720:1280",
        ]
        | Omit = omit,
        reference_audio: Iterable[image_to_video_create_params.Seedance2MiniReferenceAudio] | Omit = omit,
        seed: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from an image.

        Args:
          prompt_image: An image or array of images. Use position `first`/`last` for keyframe mode, or
              omit position for reference images. The two modes cannot be mixed.

          audio: Whether to generate audio for the video.

          bitrate: Bitrate of the output video. `high` keeps more detail with fewer compression
              artifacts, at a larger file size. Defaults to `standard`.

          duration: Seconds of video to generate, or `auto` to let the model choose. `auto` is
              billed at the variant maximum up front; unused credits are refunded after the
              generation finishes.

          prompt_text: An optional text prompt up to 10000 characters describing what should appear in
              the output.

          ratio: The resolution of the output video. Seedance 2.0 Mini supports 480p and 720p
              only.

          reference_audio: An optional array of audio references. The total combined duration must not
              exceed 15 seconds.

          seed: If unspecified, a random number is chosen. Varying the seed integer is a way to
              get different results for the same other request parameters. Using the same seed
              integer for an identical request will produce similar results.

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
        model: Literal["gemini_omni_flash"],
        prompt_image: Union[str, Iterable[image_to_video_create_params.GeminiOmniFlashPromptImagePromptImage]],
        duration: int | Omit = omit,
        prompt_text: str | Omit = omit,
        ratio: Literal["1280:720", "720:1280"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from an image.

        Args:
          prompt_image: An image to use as the first frame of the output video. Gemini Omni Flash only
              supports a first frame.

          duration: The duration of the output video in seconds, as a whole number from 3 to 10.

          prompt_text: An optional text prompt describing how the video should evolve from the first
              frame.

          ratio: The aspect ratio of the output video: `1280:720` (landscape) or `720:1280`
              (portrait).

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
        model: Literal["grok_imagine_1_5"],
        prompt_image: Union[str, Iterable[image_to_video_create_params.GrokImagine1_5PromptImagePromptImage]],
        duration: int | Omit = omit,
        prompt_text: str | Omit = omit,
        resolution: Literal["480p", "720p", "1080p"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from an image.

        Args:
          prompt_image: The start frame of the output video. The output keeps its aspect ratio, which
              (width / height) must be between 0.4 and 2.5. See
              [our docs](/assets/inputs#images) for image input requirements.

          duration: The number of seconds of duration for the output video.

          prompt_text: An optional text prompt describing motion or changes in the output video.

          resolution: The output resolution. Output aspect ratio follows the input image.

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
        model: Literal["wan3"],
        prompt_image: Union[str, Iterable[object]],
        prompt_text: str,
        audio: bool | Omit = omit,
        duration: int | Omit = omit,
        ratio: Literal[
            "832:480",
            "720:544",
            "624:624",
            "544:720",
            "480:832",
            "1280:720",
            "1104:832",
            "960:960",
            "832:1104",
            "720:1280",
            "1920:1080",
            "1648:1248",
            "1440:1440",
            "1248:1648",
            "1080:1920",
            "auto_480p",
            "auto_720p",
            "auto_1080p",
        ]
        | Omit = omit,
        reference_audio: Iterable[image_to_video_create_params.Wan3ReferenceAudio] | Omit = omit,
        reference_videos: Iterable[image_to_video_create_params.Wan3ReferenceVideo] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from an image.

        Args:
          prompt_image: An image or array of images. Use position `first`/`last` for keyframe mode, or
              omit position for reference images. The two modes cannot be mixed.

          prompt_text: A non-empty text prompt describing what should appear in the output.

          audio: Whether to generate audio with the video.

          duration: The number of seconds of duration for the output video.

          ratio: The resolution of the output video, as `<width>:<height>`. Keyframe
              image-to-video requests must use `auto_480p`, `auto_720p`, or `auto_1080p`
              because their aspect ratio follows the first frame.

          reference_audio: An optional array of audio references. The total combined duration must not
              exceed 15 seconds.

          reference_videos: An optional array of video references. The combined duration across all video
              references must not exceed 15 seconds. See [our docs](/assets/inputs#videos) on
              video inputs for more information.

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
        model: Literal["gemini_omni_flash_1.1"],
        prompt_image: Union[str, Iterable[image_to_video_create_params.GeminiOmniFlash1_1PromptImagePromptImage]],
        prompt_text: str,
        duration: Union[Literal["auto"], int] | Omit = omit,
        ratio: Literal["640:360", "360:640", "1280:720", "720:1280", "1920:1080", "1080:1920", "3840:2160", "2160:3840"]
        | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from an image.

        Args:
          prompt_image: An image to use as the first frame, or an array containing a first frame and
              optional last frame.

          prompt_text: A non-empty text prompt describing how the video should evolve between the
              provided frames.

          duration: The duration of the output video in seconds. Use "auto" to let the model choose
              a duration. Numeric durations must be between 3 and 10 seconds.

          ratio: The resolution and aspect ratio of the output video.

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
        model: Literal["wan3_prime"],
        prompt_image: Union[str, Iterable[object]],
        prompt_text: str,
        audio: bool | Omit = omit,
        duration: int | Omit = omit,
        ratio: Literal[
            "832:480",
            "720:544",
            "624:624",
            "544:720",
            "480:832",
            "1280:720",
            "1104:832",
            "960:960",
            "832:1104",
            "720:1280",
            "1920:1080",
            "1648:1248",
            "1440:1440",
            "1248:1648",
            "1080:1920",
            "auto_480p",
            "auto_720p",
            "auto_1080p",
        ]
        | Omit = omit,
        reference_audio: Iterable[image_to_video_create_params.Wan3PrimeReferenceAudio] | Omit = omit,
        reference_videos: Iterable[image_to_video_create_params.Wan3PrimeReferenceVideo] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from an image.

        Args:
          prompt_image: An image or array of images. Use position `first`/`last` for keyframe mode, or
              omit position for reference images. The two modes cannot be mixed.

          prompt_text: A non-empty text prompt describing what should appear in the output.

          audio: Whether to generate audio with the video.

          duration: The number of seconds of duration for the output video.

          ratio: The resolution of the output video, as `<width>:<height>`. Keyframe
              image-to-video requests must use `auto_480p`, `auto_720p`, or `auto_1080p`
              because their aspect ratio follows the first frame.

          reference_audio: An optional array of audio references. The total combined duration must not
              exceed 15 seconds.

          reference_videos: An optional array of video references. The combined duration across all video
              references must not exceed 15 seconds. See [our docs](/assets/inputs#videos) on
              video inputs for more information.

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
        model: Literal["h3_max"],
        prompt_image: Union[str, Iterable[image_to_video_create_params.H3MaxPromptImagePromptImage]],
        prompt_text: str,
        duration: int | Omit = omit,
        prompt_expansion_mode: Literal["disabled", "balanced", "quality"] | Omit = omit,
        resolution: Literal["480p", "768p"] | Omit = omit,
        seed: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from an image.

        Args:
          prompt_image: An image to use as the first frame, or an array with a first frame and
              optionally a last frame. A last frame requires a first frame. Each image must be
              at least 256 pixels on both sides.

          prompt_text: A non-empty text prompt describing what should appear in the output.

          duration: The number of seconds of duration for the output video.

          prompt_expansion_mode: How the model rewrites the prompt before generating. disabled keeps the prompt
              as written. balanced (the default) does a short rewrite. quality spends extra
              time rewriting for a stronger result.

          resolution: The output resolution. MiniMax H3 Max supports 480p and 768p.

          seed: If unspecified, a random number is chosen. Identical results also need
              promptExpansionMode set to disabled; balanced and quality rewrite the prompt and
              will not repeat.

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
        model: Literal["seedance2_5"],
        prompt_image: Union[str, Iterable[image_to_video_create_params.Seedance2_5PromptImagePromptImage]],
        audio: bool | Omit = omit,
        draft: bool | Omit = omit,
        duration: Union[int, Literal["auto"]] | Omit = omit,
        output_format: Literal["mp4", "mov"] | Omit = omit,
        prompt_text: str | Omit = omit,
        ratio: Literal[
            "992:432",
            "854:480",
            "752:560",
            "640:640",
            "560:752",
            "480:854",
            "1470:630",
            "1280:720",
            "1112:834",
            "960:960",
            "834:1112",
            "720:1280",
            "2206:946",
            "1920:1080",
            "1664:1248",
            "1440:1440",
            "1248:1664",
            "1080:1920",
            "3840:1646",
            "3840:2160",
            "3840:2880",
            "3840:3840",
            "2880:3840",
            "2160:3840",
        ]
        | Omit = omit,
        reference_audio: Iterable[image_to_video_create_params.Seedance2_5ReferenceAudio] | Omit = omit,
        seed: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from an image.

        Args:
          prompt_image: An image or array of images. Use position `first`/`last` for keyframe mode, or
              omit position for reference images. The two modes cannot be mixed.

          audio: Whether to generate audio for the video.

          draft: Generate a cheap 480p preview instead of a full-quality video. The returned task
              ID can later be enhanced to a 1080p video with the same content by passing it as
              `draftTaskId` to `text_to_video`. Drafts can be enhanced within 7 days of
              creation. Defaults to false.

          duration: Seconds of video to generate, or `auto` to let the model choose. `auto` is
              billed at the variant maximum up front; unused credits are refunded after the
              generation finishes.

          output_format: Container for the output video. `mov` keeps high colour precision for grading
              and compositing. Defaults to `mp4`. Draft mode only supports `mp4`.

          prompt_text: An optional text prompt up to 15000 characters describing what should appear in
              the output.

          ratio: The resolution of the output video. Seedance 2.5 supports 480p, 720p, 1080p, and
              4K.

          reference_audio: An optional array of audio references. The total combined duration must not
              exceed 30 seconds.

          seed: If unspecified, a random number is chosen. Varying the seed integer is a way to
              get different results for the same other request parameters. Using the same seed
              integer for an identical request will produce similar results.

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
        model: Literal["grok_imagine_1_5_lite"],
        prompt_image: Union[str, Iterable[image_to_video_create_params.GrokImagine1_5LitePromptImagePromptImage]],
        duration: int | Omit = omit,
        prompt_text: str | Omit = omit,
        ratio: Literal["auto_480p", "auto_720p", "auto_1080p"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from an image.

        Args:
          prompt_image: The start frame of the output video. The output keeps its aspect ratio, which
              (width / height) must be between 0.4 and 2.5. See
              [our docs](/assets/inputs#images) for image input requirements.

          duration: The number of seconds of duration for the output video.

          prompt_text: An optional text prompt describing motion or changes in the output video.

          ratio: The resolution of the output video. The output keeps the input image's aspect
              ratio. `auto_1080p` is rendered at 720p and upscaled.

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
        model: Literal["kling_4"],
        prompt_image: Union[str, Iterable[object]],
        duration: int | Omit = omit,
        hdr: bool | Omit = omit,
        prompt_text: str | Omit = omit,
        ratio: Literal["auto_720p", "auto_1080p", "auto_4k"] | Omit = omit,
        references: Iterable[image_to_video_create_params.Kling4Reference] | Omit = omit,
        reference_videos: Iterable[object] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from an image.

        Args:
          prompt_image: The first frame of the video, or an array with a first frame and optional middle
              and last frames. The video follows the first frame’s aspect ratio.

          duration: The duration of the output video in seconds.

          hdr: Generate 10-bit HDR output. Requires a 1080p or 4K ratio. Additional charges
              apply per output second. Defaults to false.

          prompt_text: A text prompt describing what should happen in the video.

          ratio: Output quality tier. The video keeps the input media framing.

          references: Images of characters, objects or styles to use in the video. Up to 10 images in
              total, frames included.

          reference_videos: Up to 5 videos whose style, motion or camera work should guide the output,
              together at most 30 seconds long.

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
        model: Literal["gemini_omni_flash_1.2"],
        prompt_image: Union[str, Iterable[image_to_video_create_params.GeminiOmniFlash1_2PromptImagePromptImage]],
        prompt_text: str,
        duration: Union[Literal["auto"], int] | Omit = omit,
        ratio: Literal["640:360", "360:640", "1280:720", "720:1280", "1920:1080", "1080:1920", "3840:2160", "2160:3840"]
        | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from an image.

        Args:
          prompt_image: An image to use as the first frame, or an array containing a first frame and
              optional last frame.

          prompt_text: A non-empty text prompt describing how the video should evolve between the
              provided frames.

          duration: The duration of the output video in seconds. Use "auto" to let the model choose
              a duration. Numeric durations must be between 3 and 15 seconds.

          ratio: The resolution and aspect ratio of the output video.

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
        model: Literal["kling_4_flash"],
        prompt_image: Union[str, Iterable[image_to_video_create_params.Kling4FlashPromptImageUnionMember1]],
        duration: int | Omit = omit,
        prompt_text: str | Omit = omit,
        ratio: Literal["auto_720p"] | Omit = omit,
        references: Iterable[image_to_video_create_params.Kling4FlashReference] | Omit = omit,
        reference_videos: Iterable[image_to_video_create_params.Kling4FlashReferenceVideo] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from an image.

        Args:
          prompt_image: The first frame of the video. Output framing follows this image.

          duration: The duration of the output video in seconds.

          prompt_text: A text prompt describing what should happen in the video.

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
        model: Literal["hailuo3_highspeed"],
        prompt_image: Union[str, Iterable[image_to_video_create_params.Hailuo3HighspeedPromptImageUnionMember1]],
        prompt_text: str,
        duration: int | Omit = omit,
        ratio: Literal["adaptive", "21:9", "16:9", "4:3", "1:1", "3:4", "9:16"] | Omit = omit,
        reference_audio: Iterable[image_to_video_create_params.Hailuo3HighspeedReferenceAudio] | Omit = omit,
        references: Iterable[image_to_video_create_params.Hailuo3HighspeedReference] | Omit = omit,
        reference_videos: Iterable[image_to_video_create_params.Hailuo3HighspeedReferenceVideo] | Omit = omit,
        resolution: Literal["480p", "768p"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from an image.

        Args:
          prompt_image: A HTTPS URL, Runway upload URI, or base64 data URI (e.g.
              `data:image/png;base64,...`, up to 5MB) containing an encoded image. See
              [our docs](/assets/inputs#images) on image inputs for more information.

          prompt_text: The text prompt describing the output video.

          resolution: The output video resolution.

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
        model: Literal["hailuo3_lite"],
        prompt_image: Union[str, Iterable[image_to_video_create_params.Hailuo3LitePromptImageUnionMember1]],
        prompt_text: str,
        duration: int | Omit = omit,
        ratio: Literal["adaptive", "21:9", "16:9", "4:3", "1:1", "3:4", "9:16"] | Omit = omit,
        reference_audio: Iterable[image_to_video_create_params.Hailuo3LiteReferenceAudio] | Omit = omit,
        references: Iterable[image_to_video_create_params.Hailuo3LiteReference] | Omit = omit,
        reference_videos: Iterable[image_to_video_create_params.Hailuo3LiteReferenceVideo] | Omit = omit,
        resolution: Literal["480p", "768p"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from an image.

        Args:
          prompt_image: A HTTPS URL, Runway upload URI, or base64 data URI (e.g.
              `data:image/png;base64,...`, up to 5MB) containing an encoded image. See
              [our docs](/assets/inputs#images) on image inputs for more information.

          prompt_text: The text prompt describing the output video.

          resolution: The output video resolution.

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
        model: Literal["seedance2_5_flash"],
        prompt_image: Union[str, Iterable[image_to_video_create_params.Seedance2_5FlashPromptImagePromptImage]],
        audio: bool | Omit = omit,
        duration: Union[int, Literal["auto"]] | Omit = omit,
        output_format: Literal["mp4", "mov"] | Omit = omit,
        prompt_text: str | Omit = omit,
        ratio: Literal[
            "992:432",
            "854:480",
            "752:560",
            "640:640",
            "560:752",
            "480:854",
            "1470:630",
            "1280:720",
            "1112:834",
            "960:960",
            "834:1112",
            "720:1280",
        ]
        | Omit = omit,
        reference_audio: Iterable[image_to_video_create_params.Seedance2_5FlashReferenceAudio] | Omit = omit,
        seed: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from an image.

        Args:
          prompt_image: An image or array of images. Use position `first`/`last` for keyframe mode, or
              omit position for reference images. The two modes cannot be mixed.

          audio: Whether to generate audio for the video.

          duration: Seconds of video to generate, or `auto` to let the model choose. `auto` is
              billed at the variant maximum up front; unused credits are refunded after the
              generation finishes.

          output_format: Container for the output video. `mov` keeps high colour precision for grading
              and compositing. Defaults to `mp4`.

          prompt_text: An optional text prompt up to 15000 characters describing what should appear in
              the output.

          ratio: The resolution of the output video. Seedance 2.5 Flash supports 480p and 720p.

          reference_audio: An optional array of audio references. The total combined duration must be less
              than 30 seconds.

          seed: If unspecified, a random number is chosen. Varying the seed integer is a way to
              get different results for the same other request parameters. Using the same seed
              integer for an identical request will produce similar results.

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
        model: Literal["happywan"],
        prompt_image: Union[str, Iterable[image_to_video_create_params.HappywanPromptImagePromptImage]],
        prompt_text: str,
        audio: bool | Omit = omit,
        duration: int | Omit = omit,
        ratio: Literal[
            "992:432",
            "854:480",
            "752:560",
            "640:640",
            "560:752",
            "480:854",
            "1470:630",
            "1280:720",
            "1112:834",
            "960:960",
            "834:1112",
            "720:1280",
            "2206:946",
            "1920:1080",
            "1664:1248",
            "1440:1440",
            "1248:1664",
            "1080:1920",
            "auto_480p",
            "auto_720p",
            "auto_1080p",
        ]
        | Omit = omit,
        reference_audio: Iterable[image_to_video_create_params.HappywanReferenceAudio] | Omit = omit,
        reference_videos: Iterable[image_to_video_create_params.HappywanReferenceVideo] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ImageToVideoCreateResponse:
        """
        This endpoint will start a new task to generate a video from an image.

        Args:
          prompt_image: An image or array of images. A bare image URI is treated as the `first` frame.
              Use position `first`/`last` for keyframe mode, or omit position for reference
              images. The two modes cannot be mixed, and keyframe mode cannot be combined with
              `referenceVideos` or `referenceAudio`.

          prompt_text: A text prompt describing the output. Refer to inputs as Image 1, Video 1 or
              Audio 1, numbered in the order you add each type.

          audio: Whether to generate audio with the video.

          duration: The number of seconds of duration for the output video.

          ratio: The resolution of the output video, as `<width>:<height>`, or `auto_480p`,
              `auto_720p` or `auto_1080p` to follow the framing of the inputs at that quality
              tier.

          reference_audio: An optional array of audio references, each 2 to 45 seconds long. The combined
              duration across all audio references must not exceed 45 seconds. Not allowed in
              keyframe mode (a bare `promptImage` string or an array with `position` set).

          reference_videos: An optional array of video references, each 2 to 45 seconds long. The combined
              duration across all video references must not exceed 45 seconds. See
              [our docs](/assets/inputs#videos) on video inputs for more information. Not
              allowed in keyframe mode (a bare `promptImage` string or an array with
              `position` set).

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
        model: Literal["happywan_prime"],
        prompt_image: Union[str, Iterable[image_to_video_create_params.HappywanPrimePromptImagePromptImage]],
        prompt_text: str,
        audio: bool | Omit = omit,
        duration: int | Omit = omit,
        ratio: Literal[
            "992:432",
            "854:480",
            "752:560",
            "640:640",
            "560:752",
            "480:854",
            "1470:630",
            "1280:720",
            "1112:834",
            "960:960",
            "834:1112",
            "720:1280",
            "2206:946",
            "1920:1080",
            "1664:1248",
            "1440:1440",
            "1248:1664",
            "1080:1920",
            "auto_480p",
            "auto_720p",
            "auto_1080p",
        ]
        | Omit = omit,
        reference_audio: Iterable[image_to_video_create_params.HappywanPrimeReferenceAudio] | Omit = omit,
        reference_videos: Iterable[image_to_video_create_params.HappywanPrimeReferenceVideo] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ImageToVideoCreateResponse:
        """
        This endpoint will start a new task to generate a video from an image.

        Args:
          prompt_image: An image or array of images. A bare image URI is treated as the `first` frame.
              Use position `first`/`last` for keyframe mode, or omit position for reference
              images. The two modes cannot be mixed, and keyframe mode cannot be combined with
              `referenceVideos` or `referenceAudio`.

          prompt_text: A text prompt describing the output. Refer to inputs as Image 1, Video 1 or
              Audio 1, numbered in the order you add each type.

          audio: Whether to generate audio with the video.

          duration: The number of seconds of duration for the output video.

          ratio: The resolution of the output video, as `<width>:<height>`, or `auto_480p`,
              `auto_720p` or `auto_1080p` to follow the framing of the inputs at that quality
              tier.

          reference_audio: An optional array of audio references, each 2 to 45 seconds long. The combined
              duration across all audio references must not exceed 45 seconds. Not allowed in
              keyframe mode (a bare `promptImage` string or an array with `position` set).

          reference_videos: An optional array of video references, each 2 to 45 seconds long. The combined
              duration across all video references must not exceed 45 seconds. See
              [our docs](/assets/inputs#videos) on video inputs for more information. Not
              allowed in keyframe mode (a bare `promptImage` string or an array with
              `position` set).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @required_args(
        ["duration", "model", "prompt_image", "prompt_text", "ratio"],
        ["model", "prompt_image", "ratio"],
        ["model", "prompt_image"],
        ["model", "prompt_image", "prompt_text"],
    )
    def create(
        self,
        *,
        duration: int
        | Literal[4, 6, 8]
        | Literal[5, 10]
        | Union[int, Literal["auto"]]
        | Union[Literal["auto"], int]
        | Omit = omit,
        model: Literal["gen4.5"]
        | Literal["gen4_turbo"]
        | Literal["veo3.1"]
        | Literal["veo3.1_fast"]
        | Literal["klingO3_4k"]
        | Literal["hailuo3"]
        | Literal["kling3.0_4k"]
        | Literal["happyhorse_1_0"]
        | Literal["kling2.5_turbo_pro"]
        | Literal["kling3.0_pro"]
        | Literal["kling3.0_standard"]
        | Literal["klingO3_pro"]
        | Literal["klingO3_standard"]
        | Literal["seedance2"]
        | Literal["seedance2_fast"]
        | Literal["seedance2_mini"]
        | Literal["gemini_omni_flash"]
        | Literal["grok_imagine_1_5"]
        | Literal["wan3"]
        | Literal["gemini_omni_flash_1.1"]
        | Literal["wan3_prime"]
        | Literal["h3_max"]
        | Literal["seedance2_5"]
        | Literal["grok_imagine_1_5_lite"]
        | Literal["kling_4"]
        | Literal["gemini_omni_flash_1.2"]
        | Literal["kling_4_flash"]
        | Literal["hailuo3_highspeed"]
        | Literal["hailuo3_lite"]
        | Literal["seedance2_5_flash"]
        | Literal["happywan"]
        | Literal["happywan_prime"],
        prompt_image: Union[str, Iterable[image_to_video_create_params.Gen4_5PromptImagePromptImage]]
        | Union[str, Iterable[image_to_video_create_params.Gen4TurboPromptImagePromptImage]]
        | Union[str, Iterable[image_to_video_create_params.Veo3_1PromptImagePromptImage]]
        | Union[str, Iterable[image_to_video_create_params.Veo3_1FastPromptImagePromptImage]]
        | Union[str, Iterable[image_to_video_create_params.KlingO3_4kPromptImagePromptImage]]
        | Union[str, Iterable[object]]
        | Union[str, Iterable[image_to_video_create_params.Kling3_0_4kPromptImagePromptImage]]
        | Union[str, Iterable[image_to_video_create_params.Happyhorse1_0PromptImagePromptImage]]
        | Union[str, Iterable[image_to_video_create_params.Kling2_5TurboProPromptImagePromptImage]]
        | Union[str, Iterable[image_to_video_create_params.Kling3_0ProPromptImagePromptImage]]
        | Union[str, Iterable[image_to_video_create_params.Kling3_0StandardPromptImagePromptImage]]
        | Union[str, Iterable[image_to_video_create_params.KlingO3ProPromptImagePromptImage]]
        | Union[str, Iterable[image_to_video_create_params.KlingO3StandardPromptImagePromptImage]]
        | Union[str, Iterable[image_to_video_create_params.Seedance2PromptImagePromptImage]]
        | Union[str, Iterable[image_to_video_create_params.Seedance2FastPromptImagePromptImage]]
        | Union[str, Iterable[image_to_video_create_params.Seedance2MiniPromptImagePromptImage]]
        | Union[str, Iterable[image_to_video_create_params.GeminiOmniFlashPromptImagePromptImage]]
        | Union[str, Iterable[image_to_video_create_params.GrokImagine1_5PromptImagePromptImage]]
        | Union[str, Iterable[image_to_video_create_params.GeminiOmniFlash1_1PromptImagePromptImage]]
        | Union[str, Iterable[image_to_video_create_params.H3MaxPromptImagePromptImage]]
        | Union[str, Iterable[image_to_video_create_params.Seedance2_5PromptImagePromptImage]]
        | Union[str, Iterable[image_to_video_create_params.GrokImagine1_5LitePromptImagePromptImage]]
        | Union[str, Iterable[image_to_video_create_params.GeminiOmniFlash1_2PromptImagePromptImage]]
        | Union[str, Iterable[image_to_video_create_params.Kling4FlashPromptImageUnionMember1]]
        | Union[str, Iterable[image_to_video_create_params.Hailuo3HighspeedPromptImageUnionMember1]]
        | Union[str, Iterable[image_to_video_create_params.Hailuo3LitePromptImageUnionMember1]]
        | Union[str, Iterable[image_to_video_create_params.Seedance2_5FlashPromptImagePromptImage]]
        | Union[str, Iterable[image_to_video_create_params.HappywanPromptImagePromptImage]]
        | Union[str, Iterable[image_to_video_create_params.HappywanPrimePromptImagePromptImage]],
        prompt_text: str | Omit = omit,
        ratio: Literal["1280:720", "720:1280", "1104:832", "960:960", "832:1104", "1584:672"]
        | Literal["1280:720", "720:1280", "1104:832", "832:1104", "960:960", "1584:672"]
        | Literal["1280:720", "720:1280", "1080:1920", "1920:1080"]
        | Literal["3840:2160", "2160:3840", "2880:2880"]
        | Literal["adaptive", "21:9", "16:9", "4:3", "1:1", "3:4", "9:16"]
        | Literal["1920:1080", "1080:1920", "1440:1440"]
        | Literal["1280:720", "720:1280", "960:960"]
        | Literal[
            "992:432",
            "864:496",
            "752:560",
            "640:640",
            "560:752",
            "496:864",
            "1470:630",
            "1280:720",
            "1112:834",
            "960:960",
            "834:1112",
            "720:1280",
            "2206:946",
            "1920:1080",
            "1664:1248",
            "1440:1440",
            "1248:1664",
            "1080:1920",
            "3840:1646",
            "3840:2160",
            "3840:2880",
            "3840:3840",
            "2880:3840",
            "2160:3840",
        ]
        | Literal[
            "992:432",
            "864:496",
            "752:560",
            "640:640",
            "560:752",
            "496:864",
            "1470:630",
            "1280:720",
            "1112:834",
            "960:960",
            "834:1112",
            "720:1280",
        ]
        | Literal["1280:720", "720:1280"]
        | Literal[
            "832:480",
            "720:544",
            "624:624",
            "544:720",
            "480:832",
            "1280:720",
            "1104:832",
            "960:960",
            "832:1104",
            "720:1280",
            "1920:1080",
            "1648:1248",
            "1440:1440",
            "1248:1648",
            "1080:1920",
            "auto_480p",
            "auto_720p",
            "auto_1080p",
        ]
        | Literal["640:360", "360:640", "1280:720", "720:1280", "1920:1080", "1080:1920", "3840:2160", "2160:3840"]
        | Literal[
            "992:432",
            "854:480",
            "752:560",
            "640:640",
            "560:752",
            "480:854",
            "1470:630",
            "1280:720",
            "1112:834",
            "960:960",
            "834:1112",
            "720:1280",
            "2206:946",
            "1920:1080",
            "1664:1248",
            "1440:1440",
            "1248:1664",
            "1080:1920",
            "3840:1646",
            "3840:2160",
            "3840:2880",
            "3840:3840",
            "2880:3840",
            "2160:3840",
        ]
        | Literal["auto_480p", "auto_720p", "auto_1080p"]
        | Literal["auto_720p", "auto_1080p", "auto_4k"]
        | Literal["auto_720p"]
        | Literal[
            "992:432",
            "854:480",
            "752:560",
            "640:640",
            "560:752",
            "480:854",
            "1470:630",
            "1280:720",
            "1112:834",
            "960:960",
            "834:1112",
            "720:1280",
        ]
        | Literal[
            "992:432",
            "854:480",
            "752:560",
            "640:640",
            "560:752",
            "480:854",
            "1470:630",
            "1280:720",
            "1112:834",
            "960:960",
            "834:1112",
            "720:1280",
            "2206:946",
            "1920:1080",
            "1664:1248",
            "1440:1440",
            "1248:1664",
            "1080:1920",
            "auto_480p",
            "auto_720p",
            "auto_1080p",
        ]
        | Omit = omit,
        content_moderation: image_to_video_create_params.Gen4_5ContentModeration
        | image_to_video_create_params.Gen4TurboContentModeration
        | Omit = omit,
        output_format: Literal[
            "mp4",
            "prores",
            "png_sequence",
            "hdr10",
            "hlg",
            "sdr_rec709_10bit",
            "hdr_pq_12bit_master",
            "hdr_prores",
            "hdr_png_sequence",
            "hdr_exr_sequence",
            "hdr_exr_acescg_sequence_1_3",
            "hdr_exr_acescg_sequence_2_0",
        ]
        | Literal["mp4", "mov"]
        | Omit = omit,
        prores_profile: Literal["422", "4444", "422 Proxy", "422 LT", "422 HQ", "4444 XQ"] | Omit = omit,
        seed: int | Omit = omit,
        audio: bool | Omit = omit,
        negative_prompt: str | Omit = omit,
        provider_settings: image_to_video_create_params.KlingO3_4kProviderSettings
        | image_to_video_create_params.Kling3_0_4kProviderSettings
        | image_to_video_create_params.Kling3_0ProProviderSettings
        | image_to_video_create_params.Kling3_0StandardProviderSettings
        | image_to_video_create_params.KlingO3ProProviderSettings
        | image_to_video_create_params.KlingO3StandardProviderSettings
        | Omit = omit,
        references: Union[str, Iterable[image_to_video_create_params.KlingO3_4kReferencesReferenceImage]]
        | Union[str, Iterable[image_to_video_create_params.KlingO3ProReferencesReferenceImage]]
        | Union[str, Iterable[image_to_video_create_params.KlingO3StandardReferencesReferenceImage]]
        | Iterable[image_to_video_create_params.Kling4Reference]
        | Iterable[image_to_video_create_params.Kling4FlashReference]
        | Iterable[image_to_video_create_params.Hailuo3HighspeedReference]
        | Iterable[image_to_video_create_params.Hailuo3LiteReference]
        | Omit = omit,
        reference_audio: Iterable[image_to_video_create_params.Hailuo3ReferenceAudio]
        | Iterable[image_to_video_create_params.Seedance2ReferenceAudio]
        | Iterable[image_to_video_create_params.Seedance2FastReferenceAudio]
        | Iterable[image_to_video_create_params.Seedance2MiniReferenceAudio]
        | Iterable[image_to_video_create_params.Wan3ReferenceAudio]
        | Iterable[image_to_video_create_params.Wan3PrimeReferenceAudio]
        | Iterable[image_to_video_create_params.Seedance2_5ReferenceAudio]
        | Iterable[image_to_video_create_params.Hailuo3HighspeedReferenceAudio]
        | Iterable[image_to_video_create_params.Hailuo3LiteReferenceAudio]
        | Iterable[image_to_video_create_params.Seedance2_5FlashReferenceAudio]
        | Iterable[image_to_video_create_params.HappywanReferenceAudio]
        | Iterable[image_to_video_create_params.HappywanPrimeReferenceAudio]
        | Omit = omit,
        resolution: Literal["768p", "2k", "768P", "2K"]
        | Literal["720p", "1080p", "720P", "1080P"]
        | Literal["480p", "720p", "1080p"]
        | Literal["480p", "768p"]
        | Omit = omit,
        cfg_scale: float | Omit = omit,
        bitrate: Literal["standard", "high"] | Omit = omit,
        reference_videos: Iterable[image_to_video_create_params.Wan3ReferenceVideo]
        | Iterable[image_to_video_create_params.Wan3PrimeReferenceVideo]
        | Iterable[object]
        | Iterable[image_to_video_create_params.Kling4FlashReferenceVideo]
        | Iterable[image_to_video_create_params.Hailuo3HighspeedReferenceVideo]
        | Iterable[image_to_video_create_params.Hailuo3LiteReferenceVideo]
        | Iterable[image_to_video_create_params.HappywanReferenceVideo]
        | Iterable[image_to_video_create_params.HappywanPrimeReferenceVideo]
        | Omit = omit,
        prompt_expansion_mode: Literal["disabled", "balanced", "quality"] | Omit = omit,
        draft: bool | Omit = omit,
        hdr: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        return self._post(
            "/v1/image_to_video",
            body=maybe_transform(
                {
                    "duration": duration,
                    "model": model,
                    "prompt_image": prompt_image,
                    "prompt_text": prompt_text,
                    "ratio": ratio,
                    "content_moderation": content_moderation,
                    "output_format": output_format,
                    "prores_profile": prores_profile,
                    "seed": seed,
                    "audio": audio,
                    "negative_prompt": negative_prompt,
                    "provider_settings": provider_settings,
                    "references": references,
                    "reference_audio": reference_audio,
                    "resolution": resolution,
                    "cfg_scale": cfg_scale,
                    "bitrate": bitrate,
                    "reference_videos": reference_videos,
                    "prompt_expansion_mode": prompt_expansion_mode,
                    "draft": draft,
                    "hdr": hdr,
                },
                image_to_video_create_params.ImageToVideoCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=create_waitable_resource(ImageToVideoCreateResponse, self._client),
        )


class AsyncImageToVideoResource(AsyncAPIResource):
    """These endpoints all kick off tasks to create generations."""

    @cached_property
    def with_raw_response(self) -> AsyncImageToVideoResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/runwayml/sdk-python#accessing-raw-response-data-eg-headers
        """
        return AsyncImageToVideoResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncImageToVideoResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/runwayml/sdk-python#with_streaming_response
        """
        return AsyncImageToVideoResourceWithStreamingResponse(self)

    @overload
    async def create(
        self,
        *,
        duration: int,
        model: Literal["gen4.5"],
        prompt_image: Union[str, Iterable[image_to_video_create_params.Gen4_5PromptImagePromptImage]],
        prompt_text: str,
        ratio: Literal["1280:720", "720:1280", "1104:832", "960:960", "832:1104", "1584:672"],
        content_moderation: image_to_video_create_params.Gen4_5ContentModeration | Omit = omit,
        output_format: Literal[
            "mp4",
            "prores",
            "png_sequence",
            "hdr10",
            "hlg",
            "sdr_rec709_10bit",
            "hdr_pq_12bit_master",
            "hdr_prores",
            "hdr_png_sequence",
            "hdr_exr_sequence",
            "hdr_exr_acescg_sequence_1_3",
            "hdr_exr_acescg_sequence_2_0",
        ]
        | Omit = omit,
        prores_profile: Literal["422", "4444", "422 Proxy", "422 LT", "422 HQ", "4444 XQ"] | Omit = omit,
        seed: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from an image.

        Args:
          duration: The number of seconds of duration for the output video. Must be an integer from
              2 to 10.

          prompt_image: A HTTPS URL, Runway upload URI, or base64 data URI (e.g.
              `data:image/png;base64,...`, up to 5MB) containing an encoded image. See
              [our docs](/assets/inputs#images) on image inputs for more information.

          prompt_text: A non-empty string up to 1000 characters (measured in UTF-16 code units). This
              should describe in detail what should appear in the output.

          ratio: The resolution of the output video.

          content_moderation: Settings that affect the behavior of the content moderation system.

          output_format: The container/encoding of the output. `mp4` (default) returns an H.264 .mp4.
              `prores` returns a ProRes .mov. `png_sequence` returns a .zip of PNG frames
              (plus a separate .wav artifact when the output has audio). `hdr10` (HEVC Main
              10, BT.2020 + PQ) and `hlg` (HEVC Main 10, BT.2020 + HLG) return true-HDR 10-bit
              .mp4s; `sdr_rec709_10bit` returns a 10-bit Rec.709 HEVC .mp4 for SDR grading
              pipelines; `hdr_pq_12bit_master` returns a 12-bit 4:4:4 BT.2020 + PQ HEVC .mov
              with measured HDR10 content-light metadata for mastering; `hdr_prores` returns a
              BT.2020 + PQ ProRes .mov editorial mezzanine, whose tier is selectable with
              `proresProfile` (`422`, `422 HQ`, or `4444`; defaults to `422 HQ`);
              `hdr_png_sequence` returns a .zip of 16-bit PNG frames carrying the PQ signal
              losslessly (plus a colorimetry.json sidecar and a separate .wav when the output
              has audio); `hdr_exr_sequence` returns a .zip of half-float OpenEXR frames
              carrying the HDR signal as linear BT.2020 display light, 1.0 = 100 nits (plus a
              colorimetry.json sidecar and a separate .wav when the output has audio);
              `hdr_exr_acescg_sequence_1_3` returns the same delivery as scene-referred ACEScg
              (inverted through the ACES 1.3 Output Transform), reading correctly with the
              stock `ACES - ACEScg` input transform in ACES-configured pipelines, with VFX
              sequence frame naming (frame.0001.exr). Non-mp4 formats incur an additional
              per-second credit surcharge: 5 credits per second for `prores` and
              `png_sequence`, and 20 credits per second for every 10-bit and deeper profile
              (including the 12-bit, 16-bit, and EXR ones), rising to 40 credits per second
              when the output is larger than 4 megapixels — that includes 1440p (2560x1440 is
              under the line, but anything larger crosses it) up through 4K.

          prores_profile: The ProRes profile to use. Only valid when `outputFormat` is `prores` or
              `hdr_prores`. For `prores`, any profile is accepted and the default is `4444`.
              For `hdr_prores`, only `422`, `422 HQ` and `4444` are available and the default
              is `422 HQ` — `422 Proxy` and `422 LT` quantize too heavily to hold the HDR
              gradients, and 12-bit output is served by `hdr_pq_12bit_master` instead of
              `4444 XQ`.

          seed: If unspecified, a random number is chosen. Varying the seed integer is a way to
              get different results for the same other request parameters. Using the same seed
              integer for an identical request will produce similar results.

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
        model: Literal["gen4_turbo"],
        prompt_image: Union[str, Iterable[image_to_video_create_params.Gen4TurboPromptImagePromptImage]],
        ratio: Literal["1280:720", "720:1280", "1104:832", "832:1104", "960:960", "1584:672"],
        content_moderation: image_to_video_create_params.Gen4TurboContentModeration | Omit = omit,
        duration: int | Omit = omit,
        prompt_text: str | Omit = omit,
        seed: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from an image.

        Args:
          prompt_image: A HTTPS URL, Runway upload URI, or base64 data URI (e.g.
              `data:image/png;base64,...`, up to 5MB) containing an encoded image. See
              [our docs](/assets/inputs#images) on image inputs for more information.

          ratio: The resolution of the output video.

          content_moderation: Settings that affect the behavior of the content moderation system.

          duration: The number of seconds of duration for the output video.

          prompt_text: A non-empty string up to 1000 characters (measured in UTF-16 code units). This
              should describe in detail what should appear in the output.

          seed: If unspecified, a random number is chosen. Varying the seed integer is a way to
              get different results for the same other request parameters. Using the same seed
              integer for an identical request will produce similar results.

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
        model: Literal["veo3.1"],
        prompt_image: Union[str, Iterable[image_to_video_create_params.Veo3_1PromptImagePromptImage]],
        ratio: Literal["1280:720", "720:1280", "1080:1920", "1920:1080"],
        audio: bool | Omit = omit,
        duration: Literal[4, 6, 8] | Omit = omit,
        negative_prompt: str | Omit = omit,
        prompt_text: str | Omit = omit,
        seed: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from an image.

        Args:
          prompt_image: You may specify an image to use as the first frame of the output video, or an
              array with a first frame and optionally a last frame. This model does not
              support generating with only a last frame.

          ratio: The resolution of the output video.

          audio: Whether to generate audio for the video. Audio inclusion affects pricing.

          duration: The number of seconds of duration for the output video.

          negative_prompt: Text describing what should not appear in the output video.

          prompt_text: A non-empty string up to 1000 characters (measured in UTF-16 code units). This
              should describe in detail what should appear in the output.

          seed: If unspecified, a random number is chosen. Varying the seed integer is a way to
              get different results for the same other request parameters. Using the same seed
              integer for an identical request will produce similar results.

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
        model: Literal["veo3.1_fast"],
        prompt_image: Union[str, Iterable[image_to_video_create_params.Veo3_1FastPromptImagePromptImage]],
        ratio: Literal["1280:720", "720:1280", "1080:1920", "1920:1080"],
        audio: bool | Omit = omit,
        duration: Literal[4, 6, 8] | Omit = omit,
        negative_prompt: str | Omit = omit,
        prompt_text: str | Omit = omit,
        seed: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from an image.

        Args:
          prompt_image: You may specify an image to use as the first frame of the output video, or an
              array with a first frame and optionally a last frame. This model does not
              support generating with only a last frame.

          ratio: The resolution of the output video.

          audio: Whether to generate audio for the video. Audio inclusion affects pricing.

          duration: The number of seconds of duration for the output video.

          negative_prompt: Text describing what should not appear in the output video.

          prompt_text: A non-empty string up to 1000 characters (measured in UTF-16 code units). This
              should describe in detail what should appear in the output.

          seed: If unspecified, a random number is chosen. Varying the seed integer is a way to
              get different results for the same other request parameters. Using the same seed
              integer for an identical request will produce similar results.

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
        model: Literal["klingO3_4k"],
        prompt_image: Union[str, Iterable[image_to_video_create_params.KlingO3_4kPromptImagePromptImage]],
        audio: bool | Omit = omit,
        duration: int | Omit = omit,
        prompt_text: str | Omit = omit,
        provider_settings: image_to_video_create_params.KlingO3_4kProviderSettings | Omit = omit,
        ratio: Literal["3840:2160", "2160:3840", "2880:2880"] | Omit = omit,
        references: Union[str, Iterable[image_to_video_create_params.KlingO3_4kReferencesReferenceImage]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from an image.

        Args:
          prompt_image: You may specify an image to use as the first frame of the output video, or an
              array with a first frame and optionally a last frame. When both keyframes are
              provided, output aspect ratio follows the first frame. See
              [image inputs](/assets/inputs#images) for file size limits.

          audio: Whether to generate audio for the video.

          duration: The number of seconds of duration for the output video.

          prompt_text: A text prompt describing what should appear in the output video.

          provider_settings: Provider-specific settings for multishot video generation.

          ratio: The resolution of the output video.

          references: An optional array of reference images (up to 7). See
              [our docs](/assets/inputs#images) on image inputs for more information.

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
        model: Literal["hailuo3"],
        prompt_image: Union[str, Iterable[object]],
        prompt_text: str,
        duration: int | Omit = omit,
        ratio: Literal["adaptive", "21:9", "16:9", "4:3", "1:1", "3:4", "9:16"] | Omit = omit,
        reference_audio: Iterable[image_to_video_create_params.Hailuo3ReferenceAudio] | Omit = omit,
        resolution: Literal["768p", "2k", "768P", "2K"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from an image.

        Args:
          prompt_image: An image or array of images. Use position `first`/`last` for keyframe mode, or
              omit position for reference images. The two modes cannot be mixed.

          prompt_text: A non-empty text prompt describing what should appear in the output.

          duration: The number of seconds of duration for the output video.

          ratio: The aspect ratio of the output video. Use adaptive only when image or video
              references are provided; text-only requests require a concrete ratio.

          reference_audio: An optional array of audio references. Audio references require a text prompt,
              and the total combined duration must not exceed 15 seconds.

          resolution: The output resolution. Hailuo 3.0 supports 768p and 2k.

              - `768P` - Deprecated: Use "768p" instead.
              - `2K` - Deprecated: Use "2k" instead.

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
        model: Literal["kling3.0_4k"],
        prompt_image: Union[str, Iterable[image_to_video_create_params.Kling3_0_4kPromptImagePromptImage]],
        audio: bool | Omit = omit,
        cfg_scale: float | Omit = omit,
        duration: int | Omit = omit,
        prompt_text: str | Omit = omit,
        provider_settings: image_to_video_create_params.Kling3_0_4kProviderSettings | Omit = omit,
        ratio: Literal["3840:2160", "2160:3840", "2880:2880"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from an image.

        Args:
          prompt_image: You may specify an image to use as the first frame of the output video, or an
              array with a first frame and optionally a last frame. When both keyframes are
              provided, output aspect ratio follows the first frame. See
              [image inputs](/assets/inputs#images) for file size limits.

          audio: Whether to generate audio for the video.

          cfg_scale: Creativity/freedom scale for generation. 0 gives the model maximum creative
              freedom, 1 makes it follow the prompt most strictly. Defaults to 0.5.

          duration: The number of seconds of duration for the output video.

          prompt_text: A text prompt describing what should appear in the output video.

          provider_settings: Provider-specific settings for multishot video generation.

          ratio: The resolution of the output video.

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
        model: Literal["happyhorse_1_0"],
        prompt_image: Union[str, Iterable[image_to_video_create_params.Happyhorse1_0PromptImagePromptImage]],
        duration: int | Omit = omit,
        prompt_text: str | Omit = omit,
        resolution: Literal["720p", "1080p", "720P", "1080P"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from an image.

        Args:
          prompt_image: A HTTPS URL, Runway upload URI, or base64 data URI (e.g.
              `data:image/png;base64,...`, up to 5MB) containing an encoded image. See
              [our docs](/assets/inputs#images) on image inputs for more information.

          duration: The number of seconds of duration for the output video.

          prompt_text: A string up to 2500 characters (measured in UTF-16 code units) describing motion
              or changes in the output video.

          resolution: Output quality tier. Output aspect ratio follows the input image.

              - `720P` - Deprecated: Use "720p" instead.
              - `1080P` - Deprecated: Use "1080p" instead.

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
        model: Literal["kling2.5_turbo_pro"],
        prompt_image: Union[str, Iterable[image_to_video_create_params.Kling2_5TurboProPromptImagePromptImage]],
        prompt_text: str,
        cfg_scale: float | Omit = omit,
        duration: Literal[5, 10] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from an image.

        Args:
          prompt_image: Image for the first frame of the output video, or an array with first and
              optionally last frames. Output aspect ratio follows the input image; `ratio` is
              not supported on image-to-video. See [image inputs](/assets/inputs#images) for
              file size limits.

          prompt_text: A text prompt describing what should appear in the output video.

          cfg_scale: Creativity/freedom scale for generation. 0 gives the model maximum creative
              freedom, 1 makes it follow the prompt most strictly. Defaults to 0.5.

          duration: The duration of the output video in seconds. Defaults to 5.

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
        model: Literal["kling3.0_pro"],
        prompt_image: Union[str, Iterable[image_to_video_create_params.Kling3_0ProPromptImagePromptImage]],
        audio: bool | Omit = omit,
        cfg_scale: float | Omit = omit,
        duration: int | Omit = omit,
        prompt_text: str | Omit = omit,
        provider_settings: image_to_video_create_params.Kling3_0ProProviderSettings | Omit = omit,
        ratio: Literal["1920:1080", "1080:1920", "1440:1440"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from an image.

        Args:
          prompt_image: You may specify an image to use as the first frame of the output video, or an
              array with a first frame and optionally a last frame. When both keyframes are
              provided, output aspect ratio follows the first frame. See
              [image inputs](/assets/inputs#images) for file size limits.

          audio: Whether to generate audio for the video.

          cfg_scale: Creativity/freedom scale for generation. 0 gives the model maximum creative
              freedom, 1 makes it follow the prompt most strictly. Defaults to 0.5.

          duration: The number of seconds of duration for the output video.

          prompt_text: A text prompt describing what should appear in the output video.

          provider_settings: Provider-specific settings for multishot video generation.

          ratio: The resolution of the output video.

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
        model: Literal["kling3.0_standard"],
        prompt_image: Union[str, Iterable[image_to_video_create_params.Kling3_0StandardPromptImagePromptImage]],
        audio: bool | Omit = omit,
        cfg_scale: float | Omit = omit,
        duration: int | Omit = omit,
        prompt_text: str | Omit = omit,
        provider_settings: image_to_video_create_params.Kling3_0StandardProviderSettings | Omit = omit,
        ratio: Literal["1280:720", "720:1280", "960:960"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from an image.

        Args:
          prompt_image: You may specify an image to use as the first frame of the output video, or an
              array with a first frame and optionally a last frame. When both keyframes are
              provided, output aspect ratio follows the first frame. See
              [image inputs](/assets/inputs#images) for file size limits.

          audio: Whether to generate audio for the video.

          cfg_scale: Creativity/freedom scale for generation. 0 gives the model maximum creative
              freedom, 1 makes it follow the prompt most strictly. Defaults to 0.5.

          duration: The number of seconds of duration for the output video.

          prompt_text: A text prompt describing what should appear in the output video.

          provider_settings: Provider-specific settings for multishot video generation.

          ratio: The resolution of the output video.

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
        model: Literal["klingO3_pro"],
        prompt_image: Union[str, Iterable[image_to_video_create_params.KlingO3ProPromptImagePromptImage]],
        audio: bool | Omit = omit,
        duration: int | Omit = omit,
        prompt_text: str | Omit = omit,
        provider_settings: image_to_video_create_params.KlingO3ProProviderSettings | Omit = omit,
        ratio: Literal["1920:1080", "1080:1920", "1440:1440"] | Omit = omit,
        references: Union[str, Iterable[image_to_video_create_params.KlingO3ProReferencesReferenceImage]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from an image.

        Args:
          prompt_image: You may specify an image to use as the first frame of the output video, or an
              array with a first frame and optionally a last frame. When both keyframes are
              provided, output aspect ratio follows the first frame. See
              [image inputs](/assets/inputs#images) for file size limits.

          audio: Whether to generate audio for the video.

          duration: The number of seconds of duration for the output video.

          prompt_text: A text prompt describing what should appear in the output video.

          provider_settings: Provider-specific settings for multishot video generation.

          ratio: The resolution of the output video.

          references: An optional array of reference images (up to 7). See
              [our docs](/assets/inputs#images) on image inputs for more information.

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
        model: Literal["klingO3_standard"],
        prompt_image: Union[str, Iterable[image_to_video_create_params.KlingO3StandardPromptImagePromptImage]],
        audio: bool | Omit = omit,
        duration: int | Omit = omit,
        prompt_text: str | Omit = omit,
        provider_settings: image_to_video_create_params.KlingO3StandardProviderSettings | Omit = omit,
        ratio: Literal["1280:720", "720:1280", "960:960"] | Omit = omit,
        references: Union[str, Iterable[image_to_video_create_params.KlingO3StandardReferencesReferenceImage]]
        | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from an image.

        Args:
          prompt_image: You may specify an image to use as the first frame of the output video, or an
              array with a first frame and optionally a last frame. When both keyframes are
              provided, output aspect ratio follows the first frame. See
              [image inputs](/assets/inputs#images) for file size limits.

          audio: Whether to generate audio for the video.

          duration: The number of seconds of duration for the output video.

          prompt_text: A text prompt describing what should appear in the output video.

          provider_settings: Provider-specific settings for multishot video generation.

          ratio: The resolution of the output video.

          references: An optional array of reference images (up to 7). See
              [our docs](/assets/inputs#images) on image inputs for more information.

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
        model: Literal["seedance2"],
        prompt_image: Union[str, Iterable[image_to_video_create_params.Seedance2PromptImagePromptImage]],
        audio: bool | Omit = omit,
        bitrate: Literal["standard", "high"] | Omit = omit,
        duration: Union[int, Literal["auto"]] | Omit = omit,
        prompt_text: str | Omit = omit,
        ratio: Literal[
            "992:432",
            "864:496",
            "752:560",
            "640:640",
            "560:752",
            "496:864",
            "1470:630",
            "1280:720",
            "1112:834",
            "960:960",
            "834:1112",
            "720:1280",
            "2206:946",
            "1920:1080",
            "1664:1248",
            "1440:1440",
            "1248:1664",
            "1080:1920",
            "3840:1646",
            "3840:2160",
            "3840:2880",
            "3840:3840",
            "2880:3840",
            "2160:3840",
        ]
        | Omit = omit,
        reference_audio: Iterable[image_to_video_create_params.Seedance2ReferenceAudio] | Omit = omit,
        seed: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from an image.

        Args:
          prompt_image: An image or array of images. Use position `first`/`last` for keyframe mode, or
              omit position for reference images. The two modes cannot be mixed.

          audio: Whether to generate audio for the video.

          bitrate: Bitrate of the output video. `high` keeps more detail with fewer compression
              artifacts, at a larger file size. Defaults to `standard`.

          duration: Seconds of video to generate, or `auto` to let the model choose. `auto` is
              billed at the variant maximum up front; unused credits are refunded after the
              generation finishes.

          prompt_text: An optional text prompt up to 10000 characters describing what should appear in
              the output.

          ratio: The resolution of the output video.

          reference_audio: An optional array of audio references. The total combined duration must not
              exceed 15 seconds.

          seed: If unspecified, a random number is chosen. Varying the seed integer is a way to
              get different results for the same other request parameters. Using the same seed
              integer for an identical request will produce similar results.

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
        model: Literal["seedance2_fast"],
        prompt_image: Union[str, Iterable[image_to_video_create_params.Seedance2FastPromptImagePromptImage]],
        audio: bool | Omit = omit,
        bitrate: Literal["standard", "high"] | Omit = omit,
        duration: Union[int, Literal["auto"]] | Omit = omit,
        prompt_text: str | Omit = omit,
        ratio: Literal[
            "992:432",
            "864:496",
            "752:560",
            "640:640",
            "560:752",
            "496:864",
            "1470:630",
            "1280:720",
            "1112:834",
            "960:960",
            "834:1112",
            "720:1280",
        ]
        | Omit = omit,
        reference_audio: Iterable[image_to_video_create_params.Seedance2FastReferenceAudio] | Omit = omit,
        seed: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from an image.

        Args:
          prompt_image: An image or array of images. Use position `first`/`last` for keyframe mode, or
              omit position for reference images. The two modes cannot be mixed.

          audio: Whether to generate audio for the video.

          bitrate: Bitrate of the output video. `high` keeps more detail with fewer compression
              artifacts, at a larger file size. Defaults to `standard`.

          duration: Seconds of video to generate, or `auto` to let the model choose. `auto` is
              billed at the variant maximum up front; unused credits are refunded after the
              generation finishes.

          prompt_text: An optional text prompt up to 10000 characters describing what should appear in
              the output.

          ratio: The resolution of the output video. Seedance 2.0 Fast supports 480p and 720p
              only.

          reference_audio: An optional array of audio references. The total combined duration must not
              exceed 15 seconds.

          seed: If unspecified, a random number is chosen. Varying the seed integer is a way to
              get different results for the same other request parameters. Using the same seed
              integer for an identical request will produce similar results.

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
        model: Literal["seedance2_mini"],
        prompt_image: Union[str, Iterable[image_to_video_create_params.Seedance2MiniPromptImagePromptImage]],
        audio: bool | Omit = omit,
        bitrate: Literal["standard", "high"] | Omit = omit,
        duration: Union[int, Literal["auto"]] | Omit = omit,
        prompt_text: str | Omit = omit,
        ratio: Literal[
            "992:432",
            "864:496",
            "752:560",
            "640:640",
            "560:752",
            "496:864",
            "1470:630",
            "1280:720",
            "1112:834",
            "960:960",
            "834:1112",
            "720:1280",
        ]
        | Omit = omit,
        reference_audio: Iterable[image_to_video_create_params.Seedance2MiniReferenceAudio] | Omit = omit,
        seed: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from an image.

        Args:
          prompt_image: An image or array of images. Use position `first`/`last` for keyframe mode, or
              omit position for reference images. The two modes cannot be mixed.

          audio: Whether to generate audio for the video.

          bitrate: Bitrate of the output video. `high` keeps more detail with fewer compression
              artifacts, at a larger file size. Defaults to `standard`.

          duration: Seconds of video to generate, or `auto` to let the model choose. `auto` is
              billed at the variant maximum up front; unused credits are refunded after the
              generation finishes.

          prompt_text: An optional text prompt up to 10000 characters describing what should appear in
              the output.

          ratio: The resolution of the output video. Seedance 2.0 Mini supports 480p and 720p
              only.

          reference_audio: An optional array of audio references. The total combined duration must not
              exceed 15 seconds.

          seed: If unspecified, a random number is chosen. Varying the seed integer is a way to
              get different results for the same other request parameters. Using the same seed
              integer for an identical request will produce similar results.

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
        model: Literal["gemini_omni_flash"],
        prompt_image: Union[str, Iterable[image_to_video_create_params.GeminiOmniFlashPromptImagePromptImage]],
        duration: int | Omit = omit,
        prompt_text: str | Omit = omit,
        ratio: Literal["1280:720", "720:1280"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from an image.

        Args:
          prompt_image: An image to use as the first frame of the output video. Gemini Omni Flash only
              supports a first frame.

          duration: The duration of the output video in seconds, as a whole number from 3 to 10.

          prompt_text: An optional text prompt describing how the video should evolve from the first
              frame.

          ratio: The aspect ratio of the output video: `1280:720` (landscape) or `720:1280`
              (portrait).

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
        model: Literal["grok_imagine_1_5"],
        prompt_image: Union[str, Iterable[image_to_video_create_params.GrokImagine1_5PromptImagePromptImage]],
        duration: int | Omit = omit,
        prompt_text: str | Omit = omit,
        resolution: Literal["480p", "720p", "1080p"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from an image.

        Args:
          prompt_image: The start frame of the output video. The output keeps its aspect ratio, which
              (width / height) must be between 0.4 and 2.5. See
              [our docs](/assets/inputs#images) for image input requirements.

          duration: The number of seconds of duration for the output video.

          prompt_text: An optional text prompt describing motion or changes in the output video.

          resolution: The output resolution. Output aspect ratio follows the input image.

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
        model: Literal["wan3"],
        prompt_image: Union[str, Iterable[object]],
        prompt_text: str,
        audio: bool | Omit = omit,
        duration: int | Omit = omit,
        ratio: Literal[
            "832:480",
            "720:544",
            "624:624",
            "544:720",
            "480:832",
            "1280:720",
            "1104:832",
            "960:960",
            "832:1104",
            "720:1280",
            "1920:1080",
            "1648:1248",
            "1440:1440",
            "1248:1648",
            "1080:1920",
            "auto_480p",
            "auto_720p",
            "auto_1080p",
        ]
        | Omit = omit,
        reference_audio: Iterable[image_to_video_create_params.Wan3ReferenceAudio] | Omit = omit,
        reference_videos: Iterable[image_to_video_create_params.Wan3ReferenceVideo] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from an image.

        Args:
          prompt_image: An image or array of images. Use position `first`/`last` for keyframe mode, or
              omit position for reference images. The two modes cannot be mixed.

          prompt_text: A non-empty text prompt describing what should appear in the output.

          audio: Whether to generate audio with the video.

          duration: The number of seconds of duration for the output video.

          ratio: The resolution of the output video, as `<width>:<height>`. Keyframe
              image-to-video requests must use `auto_480p`, `auto_720p`, or `auto_1080p`
              because their aspect ratio follows the first frame.

          reference_audio: An optional array of audio references. The total combined duration must not
              exceed 15 seconds.

          reference_videos: An optional array of video references. The combined duration across all video
              references must not exceed 15 seconds. See [our docs](/assets/inputs#videos) on
              video inputs for more information.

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
        model: Literal["gemini_omni_flash_1.1"],
        prompt_image: Union[str, Iterable[image_to_video_create_params.GeminiOmniFlash1_1PromptImagePromptImage]],
        prompt_text: str,
        duration: Union[Literal["auto"], int] | Omit = omit,
        ratio: Literal["640:360", "360:640", "1280:720", "720:1280", "1920:1080", "1080:1920", "3840:2160", "2160:3840"]
        | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from an image.

        Args:
          prompt_image: An image to use as the first frame, or an array containing a first frame and
              optional last frame.

          prompt_text: A non-empty text prompt describing how the video should evolve between the
              provided frames.

          duration: The duration of the output video in seconds. Use "auto" to let the model choose
              a duration. Numeric durations must be between 3 and 10 seconds.

          ratio: The resolution and aspect ratio of the output video.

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
        model: Literal["wan3_prime"],
        prompt_image: Union[str, Iterable[object]],
        prompt_text: str,
        audio: bool | Omit = omit,
        duration: int | Omit = omit,
        ratio: Literal[
            "832:480",
            "720:544",
            "624:624",
            "544:720",
            "480:832",
            "1280:720",
            "1104:832",
            "960:960",
            "832:1104",
            "720:1280",
            "1920:1080",
            "1648:1248",
            "1440:1440",
            "1248:1648",
            "1080:1920",
            "auto_480p",
            "auto_720p",
            "auto_1080p",
        ]
        | Omit = omit,
        reference_audio: Iterable[image_to_video_create_params.Wan3PrimeReferenceAudio] | Omit = omit,
        reference_videos: Iterable[image_to_video_create_params.Wan3PrimeReferenceVideo] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from an image.

        Args:
          prompt_image: An image or array of images. Use position `first`/`last` for keyframe mode, or
              omit position for reference images. The two modes cannot be mixed.

          prompt_text: A non-empty text prompt describing what should appear in the output.

          audio: Whether to generate audio with the video.

          duration: The number of seconds of duration for the output video.

          ratio: The resolution of the output video, as `<width>:<height>`. Keyframe
              image-to-video requests must use `auto_480p`, `auto_720p`, or `auto_1080p`
              because their aspect ratio follows the first frame.

          reference_audio: An optional array of audio references. The total combined duration must not
              exceed 15 seconds.

          reference_videos: An optional array of video references. The combined duration across all video
              references must not exceed 15 seconds. See [our docs](/assets/inputs#videos) on
              video inputs for more information.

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
        model: Literal["h3_max"],
        prompt_image: Union[str, Iterable[image_to_video_create_params.H3MaxPromptImagePromptImage]],
        prompt_text: str,
        duration: int | Omit = omit,
        prompt_expansion_mode: Literal["disabled", "balanced", "quality"] | Omit = omit,
        resolution: Literal["480p", "768p"] | Omit = omit,
        seed: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from an image.

        Args:
          prompt_image: An image to use as the first frame, or an array with a first frame and
              optionally a last frame. A last frame requires a first frame. Each image must be
              at least 256 pixels on both sides.

          prompt_text: A non-empty text prompt describing what should appear in the output.

          duration: The number of seconds of duration for the output video.

          prompt_expansion_mode: How the model rewrites the prompt before generating. disabled keeps the prompt
              as written. balanced (the default) does a short rewrite. quality spends extra
              time rewriting for a stronger result.

          resolution: The output resolution. MiniMax H3 Max supports 480p and 768p.

          seed: If unspecified, a random number is chosen. Identical results also need
              promptExpansionMode set to disabled; balanced and quality rewrite the prompt and
              will not repeat.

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
        model: Literal["seedance2_5"],
        prompt_image: Union[str, Iterable[image_to_video_create_params.Seedance2_5PromptImagePromptImage]],
        audio: bool | Omit = omit,
        draft: bool | Omit = omit,
        duration: Union[int, Literal["auto"]] | Omit = omit,
        output_format: Literal["mp4", "mov"] | Omit = omit,
        prompt_text: str | Omit = omit,
        ratio: Literal[
            "992:432",
            "854:480",
            "752:560",
            "640:640",
            "560:752",
            "480:854",
            "1470:630",
            "1280:720",
            "1112:834",
            "960:960",
            "834:1112",
            "720:1280",
            "2206:946",
            "1920:1080",
            "1664:1248",
            "1440:1440",
            "1248:1664",
            "1080:1920",
            "3840:1646",
            "3840:2160",
            "3840:2880",
            "3840:3840",
            "2880:3840",
            "2160:3840",
        ]
        | Omit = omit,
        reference_audio: Iterable[image_to_video_create_params.Seedance2_5ReferenceAudio] | Omit = omit,
        seed: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from an image.

        Args:
          prompt_image: An image or array of images. Use position `first`/`last` for keyframe mode, or
              omit position for reference images. The two modes cannot be mixed.

          audio: Whether to generate audio for the video.

          draft: Generate a cheap 480p preview instead of a full-quality video. The returned task
              ID can later be enhanced to a 1080p video with the same content by passing it as
              `draftTaskId` to `text_to_video`. Drafts can be enhanced within 7 days of
              creation. Defaults to false.

          duration: Seconds of video to generate, or `auto` to let the model choose. `auto` is
              billed at the variant maximum up front; unused credits are refunded after the
              generation finishes.

          output_format: Container for the output video. `mov` keeps high colour precision for grading
              and compositing. Defaults to `mp4`. Draft mode only supports `mp4`.

          prompt_text: An optional text prompt up to 15000 characters describing what should appear in
              the output.

          ratio: The resolution of the output video. Seedance 2.5 supports 480p, 720p, 1080p, and
              4K.

          reference_audio: An optional array of audio references. The total combined duration must not
              exceed 30 seconds.

          seed: If unspecified, a random number is chosen. Varying the seed integer is a way to
              get different results for the same other request parameters. Using the same seed
              integer for an identical request will produce similar results.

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
        model: Literal["grok_imagine_1_5_lite"],
        prompt_image: Union[str, Iterable[image_to_video_create_params.GrokImagine1_5LitePromptImagePromptImage]],
        duration: int | Omit = omit,
        prompt_text: str | Omit = omit,
        ratio: Literal["auto_480p", "auto_720p", "auto_1080p"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from an image.

        Args:
          prompt_image: The start frame of the output video. The output keeps its aspect ratio, which
              (width / height) must be between 0.4 and 2.5. See
              [our docs](/assets/inputs#images) for image input requirements.

          duration: The number of seconds of duration for the output video.

          prompt_text: An optional text prompt describing motion or changes in the output video.

          ratio: The resolution of the output video. The output keeps the input image's aspect
              ratio. `auto_1080p` is rendered at 720p and upscaled.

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
        model: Literal["kling_4"],
        prompt_image: Union[str, Iterable[object]],
        duration: int | Omit = omit,
        hdr: bool | Omit = omit,
        prompt_text: str | Omit = omit,
        ratio: Literal["auto_720p", "auto_1080p", "auto_4k"] | Omit = omit,
        references: Iterable[image_to_video_create_params.Kling4Reference] | Omit = omit,
        reference_videos: Iterable[object] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from an image.

        Args:
          prompt_image: The first frame of the video, or an array with a first frame and optional middle
              and last frames. The video follows the first frame’s aspect ratio.

          duration: The duration of the output video in seconds.

          hdr: Generate 10-bit HDR output. Requires a 1080p or 4K ratio. Additional charges
              apply per output second. Defaults to false.

          prompt_text: A text prompt describing what should happen in the video.

          ratio: Output quality tier. The video keeps the input media framing.

          references: Images of characters, objects or styles to use in the video. Up to 10 images in
              total, frames included.

          reference_videos: Up to 5 videos whose style, motion or camera work should guide the output,
              together at most 30 seconds long.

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
        model: Literal["gemini_omni_flash_1.2"],
        prompt_image: Union[str, Iterable[image_to_video_create_params.GeminiOmniFlash1_2PromptImagePromptImage]],
        prompt_text: str,
        duration: Union[Literal["auto"], int] | Omit = omit,
        ratio: Literal["640:360", "360:640", "1280:720", "720:1280", "1920:1080", "1080:1920", "3840:2160", "2160:3840"]
        | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from an image.

        Args:
          prompt_image: An image to use as the first frame, or an array containing a first frame and
              optional last frame.

          prompt_text: A non-empty text prompt describing how the video should evolve between the
              provided frames.

          duration: The duration of the output video in seconds. Use "auto" to let the model choose
              a duration. Numeric durations must be between 3 and 15 seconds.

          ratio: The resolution and aspect ratio of the output video.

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
        model: Literal["kling_4_flash"],
        prompt_image: Union[str, Iterable[image_to_video_create_params.Kling4FlashPromptImageUnionMember1]],
        duration: int | Omit = omit,
        prompt_text: str | Omit = omit,
        ratio: Literal["auto_720p"] | Omit = omit,
        references: Iterable[image_to_video_create_params.Kling4FlashReference] | Omit = omit,
        reference_videos: Iterable[image_to_video_create_params.Kling4FlashReferenceVideo] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from an image.

        Args:
          prompt_image: The first frame of the video. Output framing follows this image.

          duration: The duration of the output video in seconds.

          prompt_text: A text prompt describing what should happen in the video.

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
        model: Literal["hailuo3_highspeed"],
        prompt_image: Union[str, Iterable[image_to_video_create_params.Hailuo3HighspeedPromptImageUnionMember1]],
        prompt_text: str,
        duration: int | Omit = omit,
        ratio: Literal["adaptive", "21:9", "16:9", "4:3", "1:1", "3:4", "9:16"] | Omit = omit,
        reference_audio: Iterable[image_to_video_create_params.Hailuo3HighspeedReferenceAudio] | Omit = omit,
        references: Iterable[image_to_video_create_params.Hailuo3HighspeedReference] | Omit = omit,
        reference_videos: Iterable[image_to_video_create_params.Hailuo3HighspeedReferenceVideo] | Omit = omit,
        resolution: Literal["480p", "768p"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from an image.

        Args:
          prompt_image: A HTTPS URL, Runway upload URI, or base64 data URI (e.g.
              `data:image/png;base64,...`, up to 5MB) containing an encoded image. See
              [our docs](/assets/inputs#images) on image inputs for more information.

          prompt_text: The text prompt describing the output video.

          resolution: The output video resolution.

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
        model: Literal["hailuo3_lite"],
        prompt_image: Union[str, Iterable[image_to_video_create_params.Hailuo3LitePromptImageUnionMember1]],
        prompt_text: str,
        duration: int | Omit = omit,
        ratio: Literal["adaptive", "21:9", "16:9", "4:3", "1:1", "3:4", "9:16"] | Omit = omit,
        reference_audio: Iterable[image_to_video_create_params.Hailuo3LiteReferenceAudio] | Omit = omit,
        references: Iterable[image_to_video_create_params.Hailuo3LiteReference] | Omit = omit,
        reference_videos: Iterable[image_to_video_create_params.Hailuo3LiteReferenceVideo] | Omit = omit,
        resolution: Literal["480p", "768p"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from an image.

        Args:
          prompt_image: A HTTPS URL, Runway upload URI, or base64 data URI (e.g.
              `data:image/png;base64,...`, up to 5MB) containing an encoded image. See
              [our docs](/assets/inputs#images) on image inputs for more information.

          prompt_text: The text prompt describing the output video.

          resolution: The output video resolution.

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
        model: Literal["seedance2_5_flash"],
        prompt_image: Union[str, Iterable[image_to_video_create_params.Seedance2_5FlashPromptImagePromptImage]],
        audio: bool | Omit = omit,
        duration: Union[int, Literal["auto"]] | Omit = omit,
        output_format: Literal["mp4", "mov"] | Omit = omit,
        prompt_text: str | Omit = omit,
        ratio: Literal[
            "992:432",
            "854:480",
            "752:560",
            "640:640",
            "560:752",
            "480:854",
            "1470:630",
            "1280:720",
            "1112:834",
            "960:960",
            "834:1112",
            "720:1280",
        ]
        | Omit = omit,
        reference_audio: Iterable[image_to_video_create_params.Seedance2_5FlashReferenceAudio] | Omit = omit,
        seed: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from an image.

        Args:
          prompt_image: An image or array of images. Use position `first`/`last` for keyframe mode, or
              omit position for reference images. The two modes cannot be mixed.

          audio: Whether to generate audio for the video.

          duration: Seconds of video to generate, or `auto` to let the model choose. `auto` is
              billed at the variant maximum up front; unused credits are refunded after the
              generation finishes.

          output_format: Container for the output video. `mov` keeps high colour precision for grading
              and compositing. Defaults to `mp4`.

          prompt_text: An optional text prompt up to 15000 characters describing what should appear in
              the output.

          ratio: The resolution of the output video. Seedance 2.5 Flash supports 480p and 720p.

          reference_audio: An optional array of audio references. The total combined duration must be less
              than 30 seconds.

          seed: If unspecified, a random number is chosen. Varying the seed integer is a way to
              get different results for the same other request parameters. Using the same seed
              integer for an identical request will produce similar results.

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
        model: Literal["happywan"],
        prompt_image: Union[str, Iterable[image_to_video_create_params.HappywanPromptImagePromptImage]],
        prompt_text: str,
        audio: bool | Omit = omit,
        duration: int | Omit = omit,
        ratio: Literal[
            "992:432",
            "854:480",
            "752:560",
            "640:640",
            "560:752",
            "480:854",
            "1470:630",
            "1280:720",
            "1112:834",
            "960:960",
            "834:1112",
            "720:1280",
            "2206:946",
            "1920:1080",
            "1664:1248",
            "1440:1440",
            "1248:1664",
            "1080:1920",
            "auto_480p",
            "auto_720p",
            "auto_1080p",
        ]
        | Omit = omit,
        reference_audio: Iterable[image_to_video_create_params.HappywanReferenceAudio] | Omit = omit,
        reference_videos: Iterable[image_to_video_create_params.HappywanReferenceVideo] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ImageToVideoCreateResponse:
        """
        This endpoint will start a new task to generate a video from an image.

        Args:
          prompt_image: An image or array of images. A bare image URI is treated as the `first` frame.
              Use position `first`/`last` for keyframe mode, or omit position for reference
              images. The two modes cannot be mixed, and keyframe mode cannot be combined with
              `referenceVideos` or `referenceAudio`.

          prompt_text: A text prompt describing the output. Refer to inputs as Image 1, Video 1 or
              Audio 1, numbered in the order you add each type.

          audio: Whether to generate audio with the video.

          duration: The number of seconds of duration for the output video.

          ratio: The resolution of the output video, as `<width>:<height>`, or `auto_480p`,
              `auto_720p` or `auto_1080p` to follow the framing of the inputs at that quality
              tier.

          reference_audio: An optional array of audio references, each 2 to 45 seconds long. The combined
              duration across all audio references must not exceed 45 seconds. Not allowed in
              keyframe mode (a bare `promptImage` string or an array with `position` set).

          reference_videos: An optional array of video references, each 2 to 45 seconds long. The combined
              duration across all video references must not exceed 45 seconds. See
              [our docs](/assets/inputs#videos) on video inputs for more information. Not
              allowed in keyframe mode (a bare `promptImage` string or an array with
              `position` set).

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
        model: Literal["happywan_prime"],
        prompt_image: Union[str, Iterable[image_to_video_create_params.HappywanPrimePromptImagePromptImage]],
        prompt_text: str,
        audio: bool | Omit = omit,
        duration: int | Omit = omit,
        ratio: Literal[
            "992:432",
            "854:480",
            "752:560",
            "640:640",
            "560:752",
            "480:854",
            "1470:630",
            "1280:720",
            "1112:834",
            "960:960",
            "834:1112",
            "720:1280",
            "2206:946",
            "1920:1080",
            "1664:1248",
            "1440:1440",
            "1248:1664",
            "1080:1920",
            "auto_480p",
            "auto_720p",
            "auto_1080p",
        ]
        | Omit = omit,
        reference_audio: Iterable[image_to_video_create_params.HappywanPrimeReferenceAudio] | Omit = omit,
        reference_videos: Iterable[image_to_video_create_params.HappywanPrimeReferenceVideo] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> ImageToVideoCreateResponse:
        """
        This endpoint will start a new task to generate a video from an image.

        Args:
          prompt_image: An image or array of images. A bare image URI is treated as the `first` frame.
              Use position `first`/`last` for keyframe mode, or omit position for reference
              images. The two modes cannot be mixed, and keyframe mode cannot be combined with
              `referenceVideos` or `referenceAudio`.

          prompt_text: A text prompt describing the output. Refer to inputs as Image 1, Video 1 or
              Audio 1, numbered in the order you add each type.

          audio: Whether to generate audio with the video.

          duration: The number of seconds of duration for the output video.

          ratio: The resolution of the output video, as `<width>:<height>`, or `auto_480p`,
              `auto_720p` or `auto_1080p` to follow the framing of the inputs at that quality
              tier.

          reference_audio: An optional array of audio references, each 2 to 45 seconds long. The combined
              duration across all audio references must not exceed 45 seconds. Not allowed in
              keyframe mode (a bare `promptImage` string or an array with `position` set).

          reference_videos: An optional array of video references, each 2 to 45 seconds long. The combined
              duration across all video references must not exceed 45 seconds. See
              [our docs](/assets/inputs#videos) on video inputs for more information. Not
              allowed in keyframe mode (a bare `promptImage` string or an array with
              `position` set).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @required_args(
        ["duration", "model", "prompt_image", "prompt_text", "ratio"],
        ["model", "prompt_image", "ratio"],
        ["model", "prompt_image"],
        ["model", "prompt_image", "prompt_text"],
    )
    async def create(
        self,
        *,
        duration: int
        | Literal[4, 6, 8]
        | Literal[5, 10]
        | Union[int, Literal["auto"]]
        | Union[Literal["auto"], int]
        | Omit = omit,
        model: Literal["gen4.5"]
        | Literal["gen4_turbo"]
        | Literal["veo3.1"]
        | Literal["veo3.1_fast"]
        | Literal["klingO3_4k"]
        | Literal["hailuo3"]
        | Literal["kling3.0_4k"]
        | Literal["happyhorse_1_0"]
        | Literal["kling2.5_turbo_pro"]
        | Literal["kling3.0_pro"]
        | Literal["kling3.0_standard"]
        | Literal["klingO3_pro"]
        | Literal["klingO3_standard"]
        | Literal["seedance2"]
        | Literal["seedance2_fast"]
        | Literal["seedance2_mini"]
        | Literal["gemini_omni_flash"]
        | Literal["grok_imagine_1_5"]
        | Literal["wan3"]
        | Literal["gemini_omni_flash_1.1"]
        | Literal["wan3_prime"]
        | Literal["h3_max"]
        | Literal["seedance2_5"]
        | Literal["grok_imagine_1_5_lite"]
        | Literal["kling_4"]
        | Literal["gemini_omni_flash_1.2"]
        | Literal["kling_4_flash"]
        | Literal["hailuo3_highspeed"]
        | Literal["hailuo3_lite"]
        | Literal["seedance2_5_flash"]
        | Literal["happywan"]
        | Literal["happywan_prime"],
        prompt_image: Union[str, Iterable[image_to_video_create_params.Gen4_5PromptImagePromptImage]]
        | Union[str, Iterable[image_to_video_create_params.Gen4TurboPromptImagePromptImage]]
        | Union[str, Iterable[image_to_video_create_params.Veo3_1PromptImagePromptImage]]
        | Union[str, Iterable[image_to_video_create_params.Veo3_1FastPromptImagePromptImage]]
        | Union[str, Iterable[image_to_video_create_params.KlingO3_4kPromptImagePromptImage]]
        | Union[str, Iterable[object]]
        | Union[str, Iterable[image_to_video_create_params.Kling3_0_4kPromptImagePromptImage]]
        | Union[str, Iterable[image_to_video_create_params.Happyhorse1_0PromptImagePromptImage]]
        | Union[str, Iterable[image_to_video_create_params.Kling2_5TurboProPromptImagePromptImage]]
        | Union[str, Iterable[image_to_video_create_params.Kling3_0ProPromptImagePromptImage]]
        | Union[str, Iterable[image_to_video_create_params.Kling3_0StandardPromptImagePromptImage]]
        | Union[str, Iterable[image_to_video_create_params.KlingO3ProPromptImagePromptImage]]
        | Union[str, Iterable[image_to_video_create_params.KlingO3StandardPromptImagePromptImage]]
        | Union[str, Iterable[image_to_video_create_params.Seedance2PromptImagePromptImage]]
        | Union[str, Iterable[image_to_video_create_params.Seedance2FastPromptImagePromptImage]]
        | Union[str, Iterable[image_to_video_create_params.Seedance2MiniPromptImagePromptImage]]
        | Union[str, Iterable[image_to_video_create_params.GeminiOmniFlashPromptImagePromptImage]]
        | Union[str, Iterable[image_to_video_create_params.GrokImagine1_5PromptImagePromptImage]]
        | Union[str, Iterable[image_to_video_create_params.GeminiOmniFlash1_1PromptImagePromptImage]]
        | Union[str, Iterable[image_to_video_create_params.H3MaxPromptImagePromptImage]]
        | Union[str, Iterable[image_to_video_create_params.Seedance2_5PromptImagePromptImage]]
        | Union[str, Iterable[image_to_video_create_params.GrokImagine1_5LitePromptImagePromptImage]]
        | Union[str, Iterable[image_to_video_create_params.GeminiOmniFlash1_2PromptImagePromptImage]]
        | Union[str, Iterable[image_to_video_create_params.Kling4FlashPromptImageUnionMember1]]
        | Union[str, Iterable[image_to_video_create_params.Hailuo3HighspeedPromptImageUnionMember1]]
        | Union[str, Iterable[image_to_video_create_params.Hailuo3LitePromptImageUnionMember1]]
        | Union[str, Iterable[image_to_video_create_params.Seedance2_5FlashPromptImagePromptImage]]
        | Union[str, Iterable[image_to_video_create_params.HappywanPromptImagePromptImage]]
        | Union[str, Iterable[image_to_video_create_params.HappywanPrimePromptImagePromptImage]],
        prompt_text: str | Omit = omit,
        ratio: Literal["1280:720", "720:1280", "1104:832", "960:960", "832:1104", "1584:672"]
        | Literal["1280:720", "720:1280", "1104:832", "832:1104", "960:960", "1584:672"]
        | Literal["1280:720", "720:1280", "1080:1920", "1920:1080"]
        | Literal["3840:2160", "2160:3840", "2880:2880"]
        | Literal["adaptive", "21:9", "16:9", "4:3", "1:1", "3:4", "9:16"]
        | Literal["1920:1080", "1080:1920", "1440:1440"]
        | Literal["1280:720", "720:1280", "960:960"]
        | Literal[
            "992:432",
            "864:496",
            "752:560",
            "640:640",
            "560:752",
            "496:864",
            "1470:630",
            "1280:720",
            "1112:834",
            "960:960",
            "834:1112",
            "720:1280",
            "2206:946",
            "1920:1080",
            "1664:1248",
            "1440:1440",
            "1248:1664",
            "1080:1920",
            "3840:1646",
            "3840:2160",
            "3840:2880",
            "3840:3840",
            "2880:3840",
            "2160:3840",
        ]
        | Literal[
            "992:432",
            "864:496",
            "752:560",
            "640:640",
            "560:752",
            "496:864",
            "1470:630",
            "1280:720",
            "1112:834",
            "960:960",
            "834:1112",
            "720:1280",
        ]
        | Literal["1280:720", "720:1280"]
        | Literal[
            "832:480",
            "720:544",
            "624:624",
            "544:720",
            "480:832",
            "1280:720",
            "1104:832",
            "960:960",
            "832:1104",
            "720:1280",
            "1920:1080",
            "1648:1248",
            "1440:1440",
            "1248:1648",
            "1080:1920",
            "auto_480p",
            "auto_720p",
            "auto_1080p",
        ]
        | Literal["640:360", "360:640", "1280:720", "720:1280", "1920:1080", "1080:1920", "3840:2160", "2160:3840"]
        | Literal[
            "992:432",
            "854:480",
            "752:560",
            "640:640",
            "560:752",
            "480:854",
            "1470:630",
            "1280:720",
            "1112:834",
            "960:960",
            "834:1112",
            "720:1280",
            "2206:946",
            "1920:1080",
            "1664:1248",
            "1440:1440",
            "1248:1664",
            "1080:1920",
            "3840:1646",
            "3840:2160",
            "3840:2880",
            "3840:3840",
            "2880:3840",
            "2160:3840",
        ]
        | Literal["auto_480p", "auto_720p", "auto_1080p"]
        | Literal["auto_720p", "auto_1080p", "auto_4k"]
        | Literal["auto_720p"]
        | Literal[
            "992:432",
            "854:480",
            "752:560",
            "640:640",
            "560:752",
            "480:854",
            "1470:630",
            "1280:720",
            "1112:834",
            "960:960",
            "834:1112",
            "720:1280",
        ]
        | Literal[
            "992:432",
            "854:480",
            "752:560",
            "640:640",
            "560:752",
            "480:854",
            "1470:630",
            "1280:720",
            "1112:834",
            "960:960",
            "834:1112",
            "720:1280",
            "2206:946",
            "1920:1080",
            "1664:1248",
            "1440:1440",
            "1248:1664",
            "1080:1920",
            "auto_480p",
            "auto_720p",
            "auto_1080p",
        ]
        | Omit = omit,
        content_moderation: image_to_video_create_params.Gen4_5ContentModeration
        | image_to_video_create_params.Gen4TurboContentModeration
        | Omit = omit,
        output_format: Literal[
            "mp4",
            "prores",
            "png_sequence",
            "hdr10",
            "hlg",
            "sdr_rec709_10bit",
            "hdr_pq_12bit_master",
            "hdr_prores",
            "hdr_png_sequence",
            "hdr_exr_sequence",
            "hdr_exr_acescg_sequence_1_3",
            "hdr_exr_acescg_sequence_2_0",
        ]
        | Literal["mp4", "mov"]
        | Omit = omit,
        prores_profile: Literal["422", "4444", "422 Proxy", "422 LT", "422 HQ", "4444 XQ"] | Omit = omit,
        seed: int | Omit = omit,
        audio: bool | Omit = omit,
        negative_prompt: str | Omit = omit,
        provider_settings: image_to_video_create_params.KlingO3_4kProviderSettings
        | image_to_video_create_params.Kling3_0_4kProviderSettings
        | image_to_video_create_params.Kling3_0ProProviderSettings
        | image_to_video_create_params.Kling3_0StandardProviderSettings
        | image_to_video_create_params.KlingO3ProProviderSettings
        | image_to_video_create_params.KlingO3StandardProviderSettings
        | Omit = omit,
        references: Union[str, Iterable[image_to_video_create_params.KlingO3_4kReferencesReferenceImage]]
        | Union[str, Iterable[image_to_video_create_params.KlingO3ProReferencesReferenceImage]]
        | Union[str, Iterable[image_to_video_create_params.KlingO3StandardReferencesReferenceImage]]
        | Iterable[image_to_video_create_params.Kling4Reference]
        | Iterable[image_to_video_create_params.Kling4FlashReference]
        | Iterable[image_to_video_create_params.Hailuo3HighspeedReference]
        | Iterable[image_to_video_create_params.Hailuo3LiteReference]
        | Omit = omit,
        reference_audio: Iterable[image_to_video_create_params.Hailuo3ReferenceAudio]
        | Iterable[image_to_video_create_params.Seedance2ReferenceAudio]
        | Iterable[image_to_video_create_params.Seedance2FastReferenceAudio]
        | Iterable[image_to_video_create_params.Seedance2MiniReferenceAudio]
        | Iterable[image_to_video_create_params.Wan3ReferenceAudio]
        | Iterable[image_to_video_create_params.Wan3PrimeReferenceAudio]
        | Iterable[image_to_video_create_params.Seedance2_5ReferenceAudio]
        | Iterable[image_to_video_create_params.Hailuo3HighspeedReferenceAudio]
        | Iterable[image_to_video_create_params.Hailuo3LiteReferenceAudio]
        | Iterable[image_to_video_create_params.Seedance2_5FlashReferenceAudio]
        | Iterable[image_to_video_create_params.HappywanReferenceAudio]
        | Iterable[image_to_video_create_params.HappywanPrimeReferenceAudio]
        | Omit = omit,
        resolution: Literal["768p", "2k", "768P", "2K"]
        | Literal["720p", "1080p", "720P", "1080P"]
        | Literal["480p", "720p", "1080p"]
        | Literal["480p", "768p"]
        | Omit = omit,
        cfg_scale: float | Omit = omit,
        bitrate: Literal["standard", "high"] | Omit = omit,
        reference_videos: Iterable[image_to_video_create_params.Wan3ReferenceVideo]
        | Iterable[image_to_video_create_params.Wan3PrimeReferenceVideo]
        | Iterable[object]
        | Iterable[image_to_video_create_params.Kling4FlashReferenceVideo]
        | Iterable[image_to_video_create_params.Hailuo3HighspeedReferenceVideo]
        | Iterable[image_to_video_create_params.Hailuo3LiteReferenceVideo]
        | Iterable[image_to_video_create_params.HappywanReferenceVideo]
        | Iterable[image_to_video_create_params.HappywanPrimeReferenceVideo]
        | Omit = omit,
        prompt_expansion_mode: Literal["disabled", "balanced", "quality"] | Omit = omit,
        draft: bool | Omit = omit,
        hdr: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        return await self._post(
            "/v1/image_to_video",
            body=await async_maybe_transform(
                {
                    "duration": duration,
                    "model": model,
                    "prompt_image": prompt_image,
                    "prompt_text": prompt_text,
                    "ratio": ratio,
                    "content_moderation": content_moderation,
                    "output_format": output_format,
                    "prores_profile": prores_profile,
                    "seed": seed,
                    "audio": audio,
                    "negative_prompt": negative_prompt,
                    "provider_settings": provider_settings,
                    "references": references,
                    "reference_audio": reference_audio,
                    "resolution": resolution,
                    "cfg_scale": cfg_scale,
                    "bitrate": bitrate,
                    "reference_videos": reference_videos,
                    "prompt_expansion_mode": prompt_expansion_mode,
                    "draft": draft,
                    "hdr": hdr,
                },
                image_to_video_create_params.ImageToVideoCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=create_async_waitable_resource(ImageToVideoCreateResponse, self._client),
        )


class ImageToVideoResourceWithRawResponse:
    def __init__(self, image_to_video: ImageToVideoResource) -> None:
        self._image_to_video = image_to_video

        self.create = to_raw_response_wrapper(
            image_to_video.create,
        )


class AsyncImageToVideoResourceWithRawResponse:
    def __init__(self, image_to_video: AsyncImageToVideoResource) -> None:
        self._image_to_video = image_to_video

        self.create = async_to_raw_response_wrapper(
            image_to_video.create,
        )


class ImageToVideoResourceWithStreamingResponse:
    def __init__(self, image_to_video: ImageToVideoResource) -> None:
        self._image_to_video = image_to_video

        self.create = to_streamed_response_wrapper(
            image_to_video.create,
        )


class AsyncImageToVideoResourceWithStreamingResponse:
    def __init__(self, image_to_video: AsyncImageToVideoResource) -> None:
        self._image_to_video = image_to_video

        self.create = async_to_streamed_response_wrapper(
            image_to_video.create,
        )
