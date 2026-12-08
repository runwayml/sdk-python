# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union, Iterable
from typing_extensions import Literal, overload

import httpx

from ..types import text_to_video_create_params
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
from ..types.text_to_video_create_response import TextToVideoCreateResponse

__all__ = ["TextToVideoResource", "AsyncTextToVideoResource"]


class TextToVideoResource(SyncAPIResource):
    """These endpoints all kick off tasks to create generations."""

    @cached_property
    def with_raw_response(self) -> TextToVideoResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/runwayml/sdk-python#accessing-raw-response-data-eg-headers
        """
        return TextToVideoResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> TextToVideoResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/runwayml/sdk-python#with_streaming_response
        """
        return TextToVideoResourceWithStreamingResponse(self)

    @overload
    def create(
        self,
        *,
        duration: int,
        model: Literal["gen4.5"],
        prompt_text: str,
        ratio: Literal["1280:720", "720:1280"],
        content_moderation: text_to_video_create_params.Gen4_5ContentModeration | Omit = omit,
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
        This endpoint will start a new task to generate a video from a text prompt.

        Args:
          duration: The number of seconds of duration for the output video. Must be an integer from
              2 to 10.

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
        model: Literal["veo3.1"],
        prompt_text: str,
        ratio: Literal["1280:720", "720:1280", "1080:1920", "1920:1080"],
        audio: bool | Omit = omit,
        duration: Literal[4, 6, 8] | Omit = omit,
        negative_prompt: str | Omit = omit,
        seed: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a text prompt.

        Args:
          prompt_text: A non-empty string up to 1000 characters (measured in UTF-16 code units). This
              should describe in detail what should appear in the output.

          ratio: The resolution of the output video.

          audio: Whether to generate audio for the video. Audio inclusion affects pricing.

          duration: The number of seconds of duration for the output video.

          negative_prompt: Text describing what should not appear in the output video.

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
        prompt_text: str,
        ratio: Literal["1280:720", "720:1280", "1080:1920", "1920:1080"],
        audio: bool | Omit = omit,
        duration: Literal[4, 6, 8] | Omit = omit,
        negative_prompt: str | Omit = omit,
        seed: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a text prompt.

        Args:
          prompt_text: A non-empty string up to 1000 characters (measured in UTF-16 code units). This
              should describe in detail what should appear in the output.

          ratio: The resolution of the output video.

          audio: Whether to generate audio for the video. Audio inclusion affects pricing.

          duration: The number of seconds of duration for the output video.

          negative_prompt: Text describing what should not appear in the output video.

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
        ratio: Literal["3840:2160", "2160:3840", "2880:2880"],
        audio: bool | Omit = omit,
        duration: int | Omit = omit,
        prompt_text: str | Omit = omit,
        provider_settings: text_to_video_create_params.KlingO3_4kProviderSettings | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a text prompt.

        Args:
          ratio: The resolution of the output video.

          audio: Whether to generate audio for the video.

          duration: The number of seconds of duration for the output video.

          prompt_text: A text prompt describing what should appear in the output video.

          provider_settings: Provider-specific settings for multishot video generation.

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
        prompt_text: str,
        duration: int | Omit = omit,
        ratio: Literal["adaptive", "21:9", "16:9", "4:3", "1:1", "3:4", "9:16"] | Omit = omit,
        reference_audio: Iterable[text_to_video_create_params.Hailuo3ReferenceAudio] | Omit = omit,
        references: Iterable[text_to_video_create_params.Hailuo3Reference] | Omit = omit,
        reference_videos: Iterable[text_to_video_create_params.Hailuo3ReferenceVideo] | Omit = omit,
        resolution: Literal["768p", "2k", "768P", "2K"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a text prompt.

        Args:
          prompt_text: A non-empty text prompt describing what should appear in the output.

          duration: The number of seconds of duration for the output video.

          ratio: The aspect ratio of the output video. Use adaptive only when image or video
              references are provided; text-only requests require a concrete ratio.

          reference_audio: An optional array of audio references. Audio references require a text prompt,
              and the total combined duration must not exceed 15 seconds.

          references: An optional array of image references (up to 9). See
              [our docs](/assets/inputs#images) on image inputs for more information.

          reference_videos: An optional array of video references. The combined duration across all video
              references must not exceed 15 seconds. See [our docs](/assets/inputs#videos) on
              video inputs for more information.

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
        ratio: Literal["3840:2160", "2160:3840", "2880:2880"],
        audio: bool | Omit = omit,
        cfg_scale: float | Omit = omit,
        duration: int | Omit = omit,
        prompt_text: str | Omit = omit,
        provider_settings: text_to_video_create_params.Kling3_0_4kProviderSettings | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a text prompt.

        Args:
          ratio: The resolution of the output video.

          audio: Whether to generate audio for the video.

          cfg_scale: Creativity/freedom scale for generation. 0 gives the model maximum creative
              freedom, 1 makes it follow the prompt most strictly. Defaults to 0.5.

          duration: The number of seconds of duration for the output video.

          prompt_text: A text prompt describing what should appear in the output video.

          provider_settings: Provider-specific settings for multishot video generation.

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
        prompt_text: str,
        duration: int | Omit = omit,
        ratio: Literal[
            "1280:720",
            "720:1280",
            "960:960",
            "1108:832",
            "832:1108",
            "1920:1080",
            "1080:1920",
            "1440:1440",
            "1662:1248",
            "1248:1662",
        ]
        | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a text prompt.

        Args:
          prompt_text: A non-empty string up to 2500 characters (measured in UTF-16 code units). This
              should describe in detail what should appear in the output.

          duration: The number of seconds of duration for the output video.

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
        model: Literal["kling2.5_turbo_pro"],
        prompt_text: str,
        cfg_scale: float | Omit = omit,
        duration: Literal[5, 10] | Omit = omit,
        ratio: Literal["1920:1080", "1440:1440", "1080:1920", "1280:720", "720:720", "720:1280"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a text prompt.

        Args:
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
        ratio: Literal["1920:1080", "1080:1920", "1440:1440"],
        audio: bool | Omit = omit,
        cfg_scale: float | Omit = omit,
        duration: int | Omit = omit,
        prompt_text: str | Omit = omit,
        provider_settings: text_to_video_create_params.Kling3_0ProProviderSettings | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a text prompt.

        Args:
          ratio: The resolution of the output video.

          audio: Whether to generate audio for the video.

          cfg_scale: Creativity/freedom scale for generation. 0 gives the model maximum creative
              freedom, 1 makes it follow the prompt most strictly. Defaults to 0.5.

          duration: The number of seconds of duration for the output video.

          prompt_text: A text prompt describing what should appear in the output video.

          provider_settings: Provider-specific settings for multishot video generation.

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
        ratio: Literal["1280:720", "720:1280", "960:960"],
        audio: bool | Omit = omit,
        cfg_scale: float | Omit = omit,
        duration: int | Omit = omit,
        prompt_text: str | Omit = omit,
        provider_settings: text_to_video_create_params.Kling3_0StandardProviderSettings | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a text prompt.

        Args:
          ratio: The resolution of the output video.

          audio: Whether to generate audio for the video.

          cfg_scale: Creativity/freedom scale for generation. 0 gives the model maximum creative
              freedom, 1 makes it follow the prompt most strictly. Defaults to 0.5.

          duration: The number of seconds of duration for the output video.

          prompt_text: A text prompt describing what should appear in the output video.

          provider_settings: Provider-specific settings for multishot video generation.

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
        ratio: Literal["1920:1080", "1080:1920", "1440:1440"],
        audio: bool | Omit = omit,
        duration: int | Omit = omit,
        prompt_text: str | Omit = omit,
        provider_settings: text_to_video_create_params.KlingO3ProProviderSettings | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a text prompt.

        Args:
          ratio: The resolution of the output video.

          audio: Whether to generate audio for the video.

          duration: The number of seconds of duration for the output video.

          prompt_text: A text prompt describing what should appear in the output video.

          provider_settings: Provider-specific settings for multishot video generation.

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
        ratio: Literal["1280:720", "720:1280", "960:960"],
        audio: bool | Omit = omit,
        duration: int | Omit = omit,
        prompt_text: str | Omit = omit,
        provider_settings: text_to_video_create_params.KlingO3StandardProviderSettings | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a text prompt.

        Args:
          ratio: The resolution of the output video.

          audio: Whether to generate audio for the video.

          duration: The number of seconds of duration for the output video.

          prompt_text: A text prompt describing what should appear in the output video.

          provider_settings: Provider-specific settings for multishot video generation.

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
        prompt_text: str,
        audio: bool | Omit = omit,
        bitrate: Literal["standard", "high"] | Omit = omit,
        duration: Union[int, Literal["auto"]] | Omit = omit,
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
        reference_audio: Iterable[text_to_video_create_params.Seedance2ReferenceAudio] | Omit = omit,
        references: Iterable[text_to_video_create_params.Seedance2Reference] | Omit = omit,
        reference_videos: Iterable[text_to_video_create_params.Seedance2ReferenceVideo] | Omit = omit,
        seed: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a text prompt.

        Args:
          prompt_text: A non-empty text prompt up to 10000 characters describing what should appear in
              the output.

          audio: Whether to generate audio for the video.

          bitrate: Bitrate of the output video. `high` keeps more detail with fewer compression
              artifacts, at a larger file size. Defaults to `standard`.

          duration: Seconds of video to generate, or `auto` to let the model choose. `auto` is
              billed at the variant maximum up front; unused credits are refunded after the
              generation finishes.

          ratio: The resolution of the output video.

          reference_audio: An optional array of audio references. The total combined duration must not
              exceed 15 seconds.

          references: An optional array of image references (up to 9). See
              [our docs](/assets/inputs#images) on image inputs for more information.

          reference_videos: An optional array of video references. The combined duration across all video
              references must not exceed 15 seconds. See [our docs](/assets/inputs#videos) on
              video inputs for more information.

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
        prompt_text: str,
        audio: bool | Omit = omit,
        bitrate: Literal["standard", "high"] | Omit = omit,
        duration: Union[int, Literal["auto"]] | Omit = omit,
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
        reference_audio: Iterable[text_to_video_create_params.Seedance2FastReferenceAudio] | Omit = omit,
        references: Iterable[text_to_video_create_params.Seedance2FastReference] | Omit = omit,
        reference_videos: Iterable[text_to_video_create_params.Seedance2FastReferenceVideo] | Omit = omit,
        seed: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a text prompt.

        Args:
          prompt_text: A non-empty text prompt up to 10000 characters describing what should appear in
              the output.

          audio: Whether to generate audio for the video.

          bitrate: Bitrate of the output video. `high` keeps more detail with fewer compression
              artifacts, at a larger file size. Defaults to `standard`.

          duration: Seconds of video to generate, or `auto` to let the model choose. `auto` is
              billed at the variant maximum up front; unused credits are refunded after the
              generation finishes.

          ratio: The resolution of the output video. Seedance 2.0 Fast supports 480p and 720p
              only.

          reference_audio: An optional array of audio references. The total combined duration must not
              exceed 15 seconds.

          references: An optional array of image references (up to 9). See
              [our docs](/assets/inputs#images) on image inputs for more information.

          reference_videos: An optional array of video references. The combined duration across all video
              references must not exceed 15 seconds. See [our docs](/assets/inputs#videos) on
              video inputs for more information.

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
        prompt_text: str,
        audio: bool | Omit = omit,
        bitrate: Literal["standard", "high"] | Omit = omit,
        duration: Union[int, Literal["auto"]] | Omit = omit,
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
        reference_audio: Iterable[text_to_video_create_params.Seedance2MiniReferenceAudio] | Omit = omit,
        references: Iterable[text_to_video_create_params.Seedance2MiniReference] | Omit = omit,
        reference_videos: Iterable[text_to_video_create_params.Seedance2MiniReferenceVideo] | Omit = omit,
        seed: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a text prompt.

        Args:
          prompt_text: A non-empty text prompt up to 10000 characters describing what should appear in
              the output.

          audio: Whether to generate audio for the video.

          bitrate: Bitrate of the output video. `high` keeps more detail with fewer compression
              artifacts, at a larger file size. Defaults to `standard`.

          duration: Seconds of video to generate, or `auto` to let the model choose. `auto` is
              billed at the variant maximum up front; unused credits are refunded after the
              generation finishes.

          ratio: The resolution of the output video. Seedance 2.0 Mini supports 480p and 720p
              only.

          reference_audio: An optional array of audio references. The total combined duration must not
              exceed 15 seconds.

          references: An optional array of image references (up to 9). See
              [our docs](/assets/inputs#images) on image inputs for more information.

          reference_videos: An optional array of video references. The combined duration across all video
              references must not exceed 15 seconds. See [our docs](/assets/inputs#videos) on
              video inputs for more information.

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
        prompt_text: str,
        duration: int | Omit = omit,
        ratio: Literal["1280:720", "720:1280"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a text prompt.

        Args:
          prompt_text: A non-empty text prompt describing the video to generate.

          duration: The duration of the output video in seconds, as a whole number from 3 to 10.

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
        prompt_text: str,
        duration: int | Omit = omit,
        ratio: Literal["1:1", "16:9", "9:16", "4:3", "3:4", "3:2", "2:3"] | Omit = omit,
        reference_audio: Iterable[text_to_video_create_params.GrokImagine1_5ReferenceAudio] | Omit = omit,
        references: Iterable[text_to_video_create_params.GrokImagine1_5Reference] | Omit = omit,
        resolution: Literal["480p", "720p", "1080p"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a text prompt.

        Args:
          prompt_text: A non-empty text prompt describing what should appear in the output.

          duration: The number of seconds of duration for the output video.

          ratio: The aspect ratio of the output video.

          reference_audio: An optional array of audio references. Audio references require at least one
              image reference, and each clip must be between 3 and 15 seconds.

          references: An optional array of image references. Referenced images can be addressed in the
              prompt as [Image 1], [Image 2], and so on. See [our docs](/assets/inputs#images)
              on image inputs for more information.

          resolution: The output resolution. Requests with image references are capped at 720p.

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
        reference_audio: Iterable[text_to_video_create_params.Wan3ReferenceAudio] | Omit = omit,
        references: Iterable[text_to_video_create_params.Wan3Reference] | Omit = omit,
        reference_videos: Iterable[text_to_video_create_params.Wan3ReferenceVideo] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a text prompt.

        Args:
          prompt_text: A non-empty text prompt describing what should appear in the output.

          audio: Whether to generate audio with the video.

          duration: The number of seconds of duration for the output video.

          ratio: The resolution of the output video, as `<width>:<height>`. Keyframe
              image-to-video requests must use `auto_480p`, `auto_720p`, or `auto_1080p`
              because their aspect ratio follows the first frame.

          reference_audio: An optional array of audio references. The total combined duration must not
              exceed 15 seconds.

          references: An optional array of image references (up to 10). See
              [our docs](/assets/inputs#images) on image inputs for more information.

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
        prompt_text: str,
        duration: Union[Literal["auto"], int] | Omit = omit,
        ratio: Literal["640:360", "360:640", "1280:720", "720:1280", "1920:1080", "1080:1920", "3840:2160", "2160:3840"]
        | Omit = omit,
        references: Iterable[text_to_video_create_params.GeminiOmniFlash1_1Reference] | Omit = omit,
        reference_videos: Iterable[text_to_video_create_params.GeminiOmniFlash1_1ReferenceVideo] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a text prompt.

        Args:
          prompt_text: A non-empty text prompt describing the video to generate.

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
        reference_audio: Iterable[text_to_video_create_params.Wan3PrimeReferenceAudio] | Omit = omit,
        references: Iterable[text_to_video_create_params.Wan3PrimeReference] | Omit = omit,
        reference_videos: Iterable[text_to_video_create_params.Wan3PrimeReferenceVideo] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a text prompt.

        Args:
          prompt_text: A non-empty text prompt describing what should appear in the output.

          audio: Whether to generate audio with the video.

          duration: The number of seconds of duration for the output video.

          ratio: The resolution of the output video, as `<width>:<height>`. Keyframe
              image-to-video requests must use `auto_480p`, `auto_720p`, or `auto_1080p`
              because their aspect ratio follows the first frame.

          reference_audio: An optional array of audio references. The total combined duration must not
              exceed 15 seconds.

          references: An optional array of image references (up to 10). See
              [our docs](/assets/inputs#images) on image inputs for more information.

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
        This endpoint will start a new task to generate a video from a text prompt.

        Args:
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
        audio: bool | Omit = omit,
        draft: bool | Omit = omit,
        draft_task_id: str | Omit = omit,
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
        reference_audio: Iterable[text_to_video_create_params.Seedance2_5ReferenceAudio] | Omit = omit,
        references: Iterable[text_to_video_create_params.Seedance2_5Reference] | Omit = omit,
        reference_videos: Iterable[text_to_video_create_params.Seedance2_5ReferenceVideo] | Omit = omit,
        seed: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a text prompt.

        Args:
          audio: Whether to generate audio for the video. Defaults to `true`.

          draft: Generate a cheap 480p preview instead of a full-quality video. The returned task
              ID can later be enhanced to a 1080p video with the same content by passing it as
              `draftTaskId` to `text_to_video`. Drafts can be enhanced within 7 days of
              creation. Defaults to false.

          draft_task_id: The ID of a succeeded draft task to enhance to 1080p. The draft is regenerated
              with its original prompt, references, and settings, so no other generation
              fields may be provided.

          duration: Seconds of video to generate, or `auto` to let the model choose. `auto` is
              billed at the variant maximum up front; unused credits are refunded after the
              generation finishes. Defaults to 5.

          output_format: Container for the output video. `mov` keeps high colour precision for grading
              and compositing. Defaults to `mp4`. Draft mode only supports `mp4`.

          prompt_text: An optional text prompt up to 15000 characters describing what should appear in
              the output.

          ratio: The resolution of the output video. Seedance 2.5 supports 480p, 720p, 1080p, and
              4K. Defaults to `1280:720`.

          reference_audio: An optional array of audio references. The total combined duration must be less
              than 30 seconds.

          references: An optional array of image references (up to 30). See
              [our docs](/assets/inputs#images) on image inputs for more information.

          reference_videos: An optional array of video references. The combined duration across all video
              references must not exceed 30 seconds. See [our docs](/assets/inputs#videos) on
              video inputs for more information.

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
        prompt_text: str,
        duration: int | Omit = omit,
        ratio: Literal[
            "848:480",
            "480:848",
            "480:480",
            "640:480",
            "480:640",
            "720:480",
            "480:720",
            "1280:720",
            "720:1280",
            "720:720",
            "960:720",
            "720:960",
            "1088:720",
            "720:1088",
            "1904:1072",
            "1072:1904",
            "1424:1424",
            "1648:1232",
            "1232:1648",
            "1744:1152",
            "1152:1744",
        ]
        | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a text prompt.

        Args:
          prompt_text: A non-empty text prompt describing what should appear in the output.

          duration: The number of seconds of duration for the output video.

          ratio: The resolution of the output video. The 1080p sizes are rendered at 720p and
              upscaled.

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
        prompt_text: str,
        duration: int | Omit = omit,
        hdr: bool | Omit = omit,
        ratio: Literal[
            "1280:720",
            "720:1280",
            "940:940",
            "1460:624",
            "1920:1080",
            "1080:1920",
            "1440:1440",
            "2200:940",
            "3840:2160",
            "2160:3840",
            "2880:2880",
            "4396:1884",
            "auto_720p",
            "auto_1080p",
            "auto_4k",
        ]
        | Omit = omit,
        references: Iterable[text_to_video_create_params.Kling4Reference] | Omit = omit,
        reference_videos: Iterable[object] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a text prompt.

        Args:
          prompt_text: A text prompt describing what should happen in the video.

          duration: The duration of the output video in seconds.

          hdr: Generate 10-bit HDR output. Requires a 1080p or 4K ratio. Additional charges
              apply per output second. Defaults to false.

          ratio: The target output size. Use a pixel ratio such as `1280:720` or `auto_720p` /
              `auto_1080p` / `auto_4k` for adaptive framing.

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
        prompt_text: str,
        duration: Union[Literal["auto"], int] | Omit = omit,
        ratio: Literal["640:360", "360:640", "1280:720", "720:1280", "1920:1080", "1080:1920", "3840:2160", "2160:3840"]
        | Omit = omit,
        references: Iterable[text_to_video_create_params.GeminiOmniFlash1_2Reference] | Omit = omit,
        reference_videos: Iterable[text_to_video_create_params.GeminiOmniFlash1_2ReferenceVideo] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a text prompt.

        Args:
          prompt_text: A non-empty text prompt describing the video to generate.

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
        prompt_text: str,
        duration: int | Omit = omit,
        ratio: Literal["1280:720", "720:1280", "960:960", "1464:628", "auto_720p", "940:940", "1460:624"] | Omit = omit,
        references: Iterable[text_to_video_create_params.Kling4FlashReference] | Omit = omit,
        reference_videos: Iterable[text_to_video_create_params.Kling4FlashReferenceVideo] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a text prompt.

        Args:
          prompt_text: A text prompt describing what should happen in the video.

          duration: The duration of the output video in seconds.

          ratio: The output size, or auto_720p for adaptive framing. Legacy values 940:940 and
              1460:624 are accepted as aliases for 960:960 and 1464:628, respectively.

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
        prompt_text: str,
        duration: int | Omit = omit,
        ratio: Literal["adaptive", "21:9", "16:9", "4:3", "1:1", "3:4", "9:16"] | Omit = omit,
        reference_audio: Iterable[text_to_video_create_params.Hailuo3HighspeedReferenceAudio] | Omit = omit,
        references: Iterable[text_to_video_create_params.Hailuo3HighspeedReference] | Omit = omit,
        reference_videos: Iterable[text_to_video_create_params.Hailuo3HighspeedReferenceVideo] | Omit = omit,
        resolution: Literal["480p", "768p"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a text prompt.

        Args:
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
        prompt_text: str,
        duration: int | Omit = omit,
        ratio: Literal["21:9", "16:9", "4:3", "1:1", "3:4", "9:16"] | Omit = omit,
        reference_audio: Iterable[text_to_video_create_params.Hailuo3LiteReferenceAudio] | Omit = omit,
        references: Iterable[text_to_video_create_params.Hailuo3LiteReference] | Omit = omit,
        reference_videos: Iterable[text_to_video_create_params.Hailuo3LiteReferenceVideo] | Omit = omit,
        resolution: Literal["480p", "768p"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a text prompt.

        Args:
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
        reference_audio: Iterable[text_to_video_create_params.Seedance2_5FlashReferenceAudio] | Omit = omit,
        references: Iterable[text_to_video_create_params.Seedance2_5FlashReference] | Omit = omit,
        reference_videos: Iterable[text_to_video_create_params.Seedance2_5FlashReferenceVideo] | Omit = omit,
        seed: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a text prompt.

        Args:
          audio: Whether to generate audio for the video. Defaults to `true`.

          duration: Seconds of video to generate, or `auto` to let the model choose. `auto` is
              billed at the variant maximum up front; unused credits are refunded after the
              generation finishes. Defaults to 5.

          output_format: Container for the output video. `mov` keeps high colour precision for grading
              and compositing. Defaults to `mp4`.

          prompt_text: An optional text prompt up to 15000 characters describing what should appear in
              the output.

          ratio: The resolution of the output video. Seedance 2.5 Flash supports 480p and 720p.
              Defaults to `1280:720`.

          reference_audio: An optional array of audio references. The total combined duration must be less
              than 30 seconds.

          references: An optional array of image references (up to 10). See
              [our docs](/assets/inputs#images) on image inputs for more information.

          reference_videos: An optional array of video references. The combined duration across all video
              references must not exceed 30 seconds. See [our docs](/assets/inputs#videos) on
              video inputs for more information.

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
        reference_audio: Iterable[text_to_video_create_params.HappywanReferenceAudio] | Omit = omit,
        references: Iterable[text_to_video_create_params.HappywanReference] | Omit = omit,
        reference_videos: Iterable[text_to_video_create_params.HappywanReferenceVideo] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TextToVideoCreateResponse:
        """
        This endpoint will start a new task to generate a video from a text prompt.

        Args:
          prompt_text: A text prompt describing the output. Refer to inputs as Image 1, Video 1 or
              Audio 1, numbered in the order you add each type.

          audio: Whether to generate audio with the video.

          duration: The number of seconds of duration for the output video.

          ratio: The resolution of the output video, as `<width>:<height>`, or `auto_480p`,
              `auto_720p` or `auto_1080p` to follow the framing of the inputs at that quality
              tier.

          reference_audio: An optional array of audio references, each 2 to 45 seconds long. The combined
              duration across all audio references must not exceed 45 seconds.

          references: Images of characters, objects or styles to use in the video (up to 50). See
              [our docs](/assets/inputs#images) on image inputs for more information.

          reference_videos: An optional array of video references, each 2 to 45 seconds long. The combined
              duration across all video references must not exceed 45 seconds. See
              [our docs](/assets/inputs#videos) on video inputs for more information.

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
        reference_audio: Iterable[text_to_video_create_params.HappywanPrimeReferenceAudio] | Omit = omit,
        references: Iterable[text_to_video_create_params.HappywanPrimeReference] | Omit = omit,
        reference_videos: Iterable[text_to_video_create_params.HappywanPrimeReferenceVideo] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TextToVideoCreateResponse:
        """
        This endpoint will start a new task to generate a video from a text prompt.

        Args:
          prompt_text: A text prompt describing the output. Refer to inputs as Image 1, Video 1 or
              Audio 1, numbered in the order you add each type.

          audio: Whether to generate audio with the video.

          duration: The number of seconds of duration for the output video.

          ratio: The resolution of the output video, as `<width>:<height>`, or `auto_480p`,
              `auto_720p` or `auto_1080p` to follow the framing of the inputs at that quality
              tier.

          reference_audio: An optional array of audio references, each 2 to 45 seconds long. The combined
              duration across all audio references must not exceed 45 seconds.

          references: Images of characters, objects or styles to use in the video (up to 50). See
              [our docs](/assets/inputs#images) on image inputs for more information.

          reference_videos: An optional array of video references, each 2 to 45 seconds long. The combined
              duration across all video references must not exceed 45 seconds. See
              [our docs](/assets/inputs#videos) on video inputs for more information.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @required_args(
        ["duration", "model", "prompt_text", "ratio"],
        ["model", "prompt_text", "ratio"],
        ["model", "ratio"],
        ["model", "prompt_text"],
        ["model"],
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
        prompt_text: str | Omit = omit,
        ratio: Literal["1280:720", "720:1280"]
        | Literal["1280:720", "720:1280", "1080:1920", "1920:1080"]
        | Literal["3840:2160", "2160:3840", "2880:2880"]
        | Literal["adaptive", "21:9", "16:9", "4:3", "1:1", "3:4", "9:16"]
        | Literal[
            "1280:720",
            "720:1280",
            "960:960",
            "1108:832",
            "832:1108",
            "1920:1080",
            "1080:1920",
            "1440:1440",
            "1662:1248",
            "1248:1662",
        ]
        | Literal["1920:1080", "1440:1440", "1080:1920", "1280:720", "720:720", "720:1280"]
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
        | Literal["1:1", "16:9", "9:16", "4:3", "3:4", "3:2", "2:3"]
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
        | Literal[
            "848:480",
            "480:848",
            "480:480",
            "640:480",
            "480:640",
            "720:480",
            "480:720",
            "1280:720",
            "720:1280",
            "720:720",
            "960:720",
            "720:960",
            "1088:720",
            "720:1088",
            "1904:1072",
            "1072:1904",
            "1424:1424",
            "1648:1232",
            "1232:1648",
            "1744:1152",
            "1152:1744",
        ]
        | Literal[
            "1280:720",
            "720:1280",
            "940:940",
            "1460:624",
            "1920:1080",
            "1080:1920",
            "1440:1440",
            "2200:940",
            "3840:2160",
            "2160:3840",
            "2880:2880",
            "4396:1884",
            "auto_720p",
            "auto_1080p",
            "auto_4k",
        ]
        | Literal["1280:720", "720:1280", "960:960", "1464:628", "auto_720p", "940:940", "1460:624"]
        | Literal["21:9", "16:9", "4:3", "1:1", "3:4", "9:16"]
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
        content_moderation: text_to_video_create_params.Gen4_5ContentModeration | Omit = omit,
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
        provider_settings: text_to_video_create_params.KlingO3_4kProviderSettings
        | text_to_video_create_params.Kling3_0_4kProviderSettings
        | text_to_video_create_params.Kling3_0ProProviderSettings
        | text_to_video_create_params.Kling3_0StandardProviderSettings
        | text_to_video_create_params.KlingO3ProProviderSettings
        | text_to_video_create_params.KlingO3StandardProviderSettings
        | Omit = omit,
        reference_audio: Iterable[text_to_video_create_params.Hailuo3ReferenceAudio]
        | Iterable[text_to_video_create_params.Seedance2ReferenceAudio]
        | Iterable[text_to_video_create_params.Seedance2FastReferenceAudio]
        | Iterable[text_to_video_create_params.Seedance2MiniReferenceAudio]
        | Iterable[text_to_video_create_params.GrokImagine1_5ReferenceAudio]
        | Iterable[text_to_video_create_params.Wan3ReferenceAudio]
        | Iterable[text_to_video_create_params.Wan3PrimeReferenceAudio]
        | Iterable[text_to_video_create_params.Seedance2_5ReferenceAudio]
        | Iterable[text_to_video_create_params.Hailuo3HighspeedReferenceAudio]
        | Iterable[text_to_video_create_params.Hailuo3LiteReferenceAudio]
        | Iterable[text_to_video_create_params.Seedance2_5FlashReferenceAudio]
        | Iterable[text_to_video_create_params.HappywanReferenceAudio]
        | Iterable[text_to_video_create_params.HappywanPrimeReferenceAudio]
        | Omit = omit,
        references: Iterable[text_to_video_create_params.Hailuo3Reference]
        | Iterable[text_to_video_create_params.Seedance2Reference]
        | Iterable[text_to_video_create_params.Seedance2FastReference]
        | Iterable[text_to_video_create_params.Seedance2MiniReference]
        | Iterable[text_to_video_create_params.GrokImagine1_5Reference]
        | Iterable[text_to_video_create_params.Wan3Reference]
        | Iterable[text_to_video_create_params.GeminiOmniFlash1_1Reference]
        | Iterable[text_to_video_create_params.Wan3PrimeReference]
        | Iterable[text_to_video_create_params.Seedance2_5Reference]
        | Iterable[text_to_video_create_params.Kling4Reference]
        | Iterable[text_to_video_create_params.GeminiOmniFlash1_2Reference]
        | Iterable[text_to_video_create_params.Kling4FlashReference]
        | Iterable[text_to_video_create_params.Hailuo3HighspeedReference]
        | Iterable[text_to_video_create_params.Hailuo3LiteReference]
        | Iterable[text_to_video_create_params.Seedance2_5FlashReference]
        | Iterable[text_to_video_create_params.HappywanReference]
        | Iterable[text_to_video_create_params.HappywanPrimeReference]
        | Omit = omit,
        reference_videos: Iterable[text_to_video_create_params.Hailuo3ReferenceVideo]
        | Iterable[text_to_video_create_params.Seedance2ReferenceVideo]
        | Iterable[text_to_video_create_params.Seedance2FastReferenceVideo]
        | Iterable[text_to_video_create_params.Seedance2MiniReferenceVideo]
        | Iterable[text_to_video_create_params.Wan3ReferenceVideo]
        | Iterable[text_to_video_create_params.GeminiOmniFlash1_1ReferenceVideo]
        | Iterable[text_to_video_create_params.Wan3PrimeReferenceVideo]
        | Iterable[text_to_video_create_params.Seedance2_5ReferenceVideo]
        | Iterable[object]
        | Iterable[text_to_video_create_params.GeminiOmniFlash1_2ReferenceVideo]
        | Iterable[text_to_video_create_params.Kling4FlashReferenceVideo]
        | Iterable[text_to_video_create_params.Hailuo3HighspeedReferenceVideo]
        | Iterable[text_to_video_create_params.Hailuo3LiteReferenceVideo]
        | Iterable[text_to_video_create_params.Seedance2_5FlashReferenceVideo]
        | Iterable[text_to_video_create_params.HappywanReferenceVideo]
        | Iterable[text_to_video_create_params.HappywanPrimeReferenceVideo]
        | Omit = omit,
        resolution: Literal["768p", "2k", "768P", "2K"]
        | Literal["480p", "720p", "1080p"]
        | Literal["480p", "768p"]
        | Omit = omit,
        cfg_scale: float | Omit = omit,
        bitrate: Literal["standard", "high"] | Omit = omit,
        prompt_expansion_mode: Literal["disabled", "balanced", "quality"] | Omit = omit,
        draft: bool | Omit = omit,
        draft_task_id: str | Omit = omit,
        hdr: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        return self._post(
            "/v1/text_to_video",
            body=maybe_transform(
                {
                    "duration": duration,
                    "model": model,
                    "prompt_text": prompt_text,
                    "ratio": ratio,
                    "content_moderation": content_moderation,
                    "output_format": output_format,
                    "prores_profile": prores_profile,
                    "seed": seed,
                    "audio": audio,
                    "negative_prompt": negative_prompt,
                    "provider_settings": provider_settings,
                    "reference_audio": reference_audio,
                    "references": references,
                    "reference_videos": reference_videos,
                    "resolution": resolution,
                    "cfg_scale": cfg_scale,
                    "bitrate": bitrate,
                    "prompt_expansion_mode": prompt_expansion_mode,
                    "draft": draft,
                    "draft_task_id": draft_task_id,
                    "hdr": hdr,
                },
                text_to_video_create_params.TextToVideoCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=create_waitable_resource(TextToVideoCreateResponse, self._client),
        )


class AsyncTextToVideoResource(AsyncAPIResource):
    """These endpoints all kick off tasks to create generations."""

    @cached_property
    def with_raw_response(self) -> AsyncTextToVideoResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/runwayml/sdk-python#accessing-raw-response-data-eg-headers
        """
        return AsyncTextToVideoResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncTextToVideoResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/runwayml/sdk-python#with_streaming_response
        """
        return AsyncTextToVideoResourceWithStreamingResponse(self)

    @overload
    async def create(
        self,
        *,
        duration: int,
        model: Literal["gen4.5"],
        prompt_text: str,
        ratio: Literal["1280:720", "720:1280"],
        content_moderation: text_to_video_create_params.Gen4_5ContentModeration | Omit = omit,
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
        This endpoint will start a new task to generate a video from a text prompt.

        Args:
          duration: The number of seconds of duration for the output video. Must be an integer from
              2 to 10.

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
        model: Literal["veo3.1"],
        prompt_text: str,
        ratio: Literal["1280:720", "720:1280", "1080:1920", "1920:1080"],
        audio: bool | Omit = omit,
        duration: Literal[4, 6, 8] | Omit = omit,
        negative_prompt: str | Omit = omit,
        seed: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a text prompt.

        Args:
          prompt_text: A non-empty string up to 1000 characters (measured in UTF-16 code units). This
              should describe in detail what should appear in the output.

          ratio: The resolution of the output video.

          audio: Whether to generate audio for the video. Audio inclusion affects pricing.

          duration: The number of seconds of duration for the output video.

          negative_prompt: Text describing what should not appear in the output video.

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
        prompt_text: str,
        ratio: Literal["1280:720", "720:1280", "1080:1920", "1920:1080"],
        audio: bool | Omit = omit,
        duration: Literal[4, 6, 8] | Omit = omit,
        negative_prompt: str | Omit = omit,
        seed: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a text prompt.

        Args:
          prompt_text: A non-empty string up to 1000 characters (measured in UTF-16 code units). This
              should describe in detail what should appear in the output.

          ratio: The resolution of the output video.

          audio: Whether to generate audio for the video. Audio inclusion affects pricing.

          duration: The number of seconds of duration for the output video.

          negative_prompt: Text describing what should not appear in the output video.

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
        ratio: Literal["3840:2160", "2160:3840", "2880:2880"],
        audio: bool | Omit = omit,
        duration: int | Omit = omit,
        prompt_text: str | Omit = omit,
        provider_settings: text_to_video_create_params.KlingO3_4kProviderSettings | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a text prompt.

        Args:
          ratio: The resolution of the output video.

          audio: Whether to generate audio for the video.

          duration: The number of seconds of duration for the output video.

          prompt_text: A text prompt describing what should appear in the output video.

          provider_settings: Provider-specific settings for multishot video generation.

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
        prompt_text: str,
        duration: int | Omit = omit,
        ratio: Literal["adaptive", "21:9", "16:9", "4:3", "1:1", "3:4", "9:16"] | Omit = omit,
        reference_audio: Iterable[text_to_video_create_params.Hailuo3ReferenceAudio] | Omit = omit,
        references: Iterable[text_to_video_create_params.Hailuo3Reference] | Omit = omit,
        reference_videos: Iterable[text_to_video_create_params.Hailuo3ReferenceVideo] | Omit = omit,
        resolution: Literal["768p", "2k", "768P", "2K"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a text prompt.

        Args:
          prompt_text: A non-empty text prompt describing what should appear in the output.

          duration: The number of seconds of duration for the output video.

          ratio: The aspect ratio of the output video. Use adaptive only when image or video
              references are provided; text-only requests require a concrete ratio.

          reference_audio: An optional array of audio references. Audio references require a text prompt,
              and the total combined duration must not exceed 15 seconds.

          references: An optional array of image references (up to 9). See
              [our docs](/assets/inputs#images) on image inputs for more information.

          reference_videos: An optional array of video references. The combined duration across all video
              references must not exceed 15 seconds. See [our docs](/assets/inputs#videos) on
              video inputs for more information.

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
        ratio: Literal["3840:2160", "2160:3840", "2880:2880"],
        audio: bool | Omit = omit,
        cfg_scale: float | Omit = omit,
        duration: int | Omit = omit,
        prompt_text: str | Omit = omit,
        provider_settings: text_to_video_create_params.Kling3_0_4kProviderSettings | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a text prompt.

        Args:
          ratio: The resolution of the output video.

          audio: Whether to generate audio for the video.

          cfg_scale: Creativity/freedom scale for generation. 0 gives the model maximum creative
              freedom, 1 makes it follow the prompt most strictly. Defaults to 0.5.

          duration: The number of seconds of duration for the output video.

          prompt_text: A text prompt describing what should appear in the output video.

          provider_settings: Provider-specific settings for multishot video generation.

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
        prompt_text: str,
        duration: int | Omit = omit,
        ratio: Literal[
            "1280:720",
            "720:1280",
            "960:960",
            "1108:832",
            "832:1108",
            "1920:1080",
            "1080:1920",
            "1440:1440",
            "1662:1248",
            "1248:1662",
        ]
        | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a text prompt.

        Args:
          prompt_text: A non-empty string up to 2500 characters (measured in UTF-16 code units). This
              should describe in detail what should appear in the output.

          duration: The number of seconds of duration for the output video.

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
        model: Literal["kling2.5_turbo_pro"],
        prompt_text: str,
        cfg_scale: float | Omit = omit,
        duration: Literal[5, 10] | Omit = omit,
        ratio: Literal["1920:1080", "1440:1440", "1080:1920", "1280:720", "720:720", "720:1280"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a text prompt.

        Args:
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
        ratio: Literal["1920:1080", "1080:1920", "1440:1440"],
        audio: bool | Omit = omit,
        cfg_scale: float | Omit = omit,
        duration: int | Omit = omit,
        prompt_text: str | Omit = omit,
        provider_settings: text_to_video_create_params.Kling3_0ProProviderSettings | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a text prompt.

        Args:
          ratio: The resolution of the output video.

          audio: Whether to generate audio for the video.

          cfg_scale: Creativity/freedom scale for generation. 0 gives the model maximum creative
              freedom, 1 makes it follow the prompt most strictly. Defaults to 0.5.

          duration: The number of seconds of duration for the output video.

          prompt_text: A text prompt describing what should appear in the output video.

          provider_settings: Provider-specific settings for multishot video generation.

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
        ratio: Literal["1280:720", "720:1280", "960:960"],
        audio: bool | Omit = omit,
        cfg_scale: float | Omit = omit,
        duration: int | Omit = omit,
        prompt_text: str | Omit = omit,
        provider_settings: text_to_video_create_params.Kling3_0StandardProviderSettings | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a text prompt.

        Args:
          ratio: The resolution of the output video.

          audio: Whether to generate audio for the video.

          cfg_scale: Creativity/freedom scale for generation. 0 gives the model maximum creative
              freedom, 1 makes it follow the prompt most strictly. Defaults to 0.5.

          duration: The number of seconds of duration for the output video.

          prompt_text: A text prompt describing what should appear in the output video.

          provider_settings: Provider-specific settings for multishot video generation.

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
        ratio: Literal["1920:1080", "1080:1920", "1440:1440"],
        audio: bool | Omit = omit,
        duration: int | Omit = omit,
        prompt_text: str | Omit = omit,
        provider_settings: text_to_video_create_params.KlingO3ProProviderSettings | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a text prompt.

        Args:
          ratio: The resolution of the output video.

          audio: Whether to generate audio for the video.

          duration: The number of seconds of duration for the output video.

          prompt_text: A text prompt describing what should appear in the output video.

          provider_settings: Provider-specific settings for multishot video generation.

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
        ratio: Literal["1280:720", "720:1280", "960:960"],
        audio: bool | Omit = omit,
        duration: int | Omit = omit,
        prompt_text: str | Omit = omit,
        provider_settings: text_to_video_create_params.KlingO3StandardProviderSettings | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a text prompt.

        Args:
          ratio: The resolution of the output video.

          audio: Whether to generate audio for the video.

          duration: The number of seconds of duration for the output video.

          prompt_text: A text prompt describing what should appear in the output video.

          provider_settings: Provider-specific settings for multishot video generation.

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
        prompt_text: str,
        audio: bool | Omit = omit,
        bitrate: Literal["standard", "high"] | Omit = omit,
        duration: Union[int, Literal["auto"]] | Omit = omit,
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
        reference_audio: Iterable[text_to_video_create_params.Seedance2ReferenceAudio] | Omit = omit,
        references: Iterable[text_to_video_create_params.Seedance2Reference] | Omit = omit,
        reference_videos: Iterable[text_to_video_create_params.Seedance2ReferenceVideo] | Omit = omit,
        seed: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a text prompt.

        Args:
          prompt_text: A non-empty text prompt up to 10000 characters describing what should appear in
              the output.

          audio: Whether to generate audio for the video.

          bitrate: Bitrate of the output video. `high` keeps more detail with fewer compression
              artifacts, at a larger file size. Defaults to `standard`.

          duration: Seconds of video to generate, or `auto` to let the model choose. `auto` is
              billed at the variant maximum up front; unused credits are refunded after the
              generation finishes.

          ratio: The resolution of the output video.

          reference_audio: An optional array of audio references. The total combined duration must not
              exceed 15 seconds.

          references: An optional array of image references (up to 9). See
              [our docs](/assets/inputs#images) on image inputs for more information.

          reference_videos: An optional array of video references. The combined duration across all video
              references must not exceed 15 seconds. See [our docs](/assets/inputs#videos) on
              video inputs for more information.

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
        prompt_text: str,
        audio: bool | Omit = omit,
        bitrate: Literal["standard", "high"] | Omit = omit,
        duration: Union[int, Literal["auto"]] | Omit = omit,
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
        reference_audio: Iterable[text_to_video_create_params.Seedance2FastReferenceAudio] | Omit = omit,
        references: Iterable[text_to_video_create_params.Seedance2FastReference] | Omit = omit,
        reference_videos: Iterable[text_to_video_create_params.Seedance2FastReferenceVideo] | Omit = omit,
        seed: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a text prompt.

        Args:
          prompt_text: A non-empty text prompt up to 10000 characters describing what should appear in
              the output.

          audio: Whether to generate audio for the video.

          bitrate: Bitrate of the output video. `high` keeps more detail with fewer compression
              artifacts, at a larger file size. Defaults to `standard`.

          duration: Seconds of video to generate, or `auto` to let the model choose. `auto` is
              billed at the variant maximum up front; unused credits are refunded after the
              generation finishes.

          ratio: The resolution of the output video. Seedance 2.0 Fast supports 480p and 720p
              only.

          reference_audio: An optional array of audio references. The total combined duration must not
              exceed 15 seconds.

          references: An optional array of image references (up to 9). See
              [our docs](/assets/inputs#images) on image inputs for more information.

          reference_videos: An optional array of video references. The combined duration across all video
              references must not exceed 15 seconds. See [our docs](/assets/inputs#videos) on
              video inputs for more information.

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
        prompt_text: str,
        audio: bool | Omit = omit,
        bitrate: Literal["standard", "high"] | Omit = omit,
        duration: Union[int, Literal["auto"]] | Omit = omit,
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
        reference_audio: Iterable[text_to_video_create_params.Seedance2MiniReferenceAudio] | Omit = omit,
        references: Iterable[text_to_video_create_params.Seedance2MiniReference] | Omit = omit,
        reference_videos: Iterable[text_to_video_create_params.Seedance2MiniReferenceVideo] | Omit = omit,
        seed: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a text prompt.

        Args:
          prompt_text: A non-empty text prompt up to 10000 characters describing what should appear in
              the output.

          audio: Whether to generate audio for the video.

          bitrate: Bitrate of the output video. `high` keeps more detail with fewer compression
              artifacts, at a larger file size. Defaults to `standard`.

          duration: Seconds of video to generate, or `auto` to let the model choose. `auto` is
              billed at the variant maximum up front; unused credits are refunded after the
              generation finishes.

          ratio: The resolution of the output video. Seedance 2.0 Mini supports 480p and 720p
              only.

          reference_audio: An optional array of audio references. The total combined duration must not
              exceed 15 seconds.

          references: An optional array of image references (up to 9). See
              [our docs](/assets/inputs#images) on image inputs for more information.

          reference_videos: An optional array of video references. The combined duration across all video
              references must not exceed 15 seconds. See [our docs](/assets/inputs#videos) on
              video inputs for more information.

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
        prompt_text: str,
        duration: int | Omit = omit,
        ratio: Literal["1280:720", "720:1280"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a text prompt.

        Args:
          prompt_text: A non-empty text prompt describing the video to generate.

          duration: The duration of the output video in seconds, as a whole number from 3 to 10.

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
        prompt_text: str,
        duration: int | Omit = omit,
        ratio: Literal["1:1", "16:9", "9:16", "4:3", "3:4", "3:2", "2:3"] | Omit = omit,
        reference_audio: Iterable[text_to_video_create_params.GrokImagine1_5ReferenceAudio] | Omit = omit,
        references: Iterable[text_to_video_create_params.GrokImagine1_5Reference] | Omit = omit,
        resolution: Literal["480p", "720p", "1080p"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a text prompt.

        Args:
          prompt_text: A non-empty text prompt describing what should appear in the output.

          duration: The number of seconds of duration for the output video.

          ratio: The aspect ratio of the output video.

          reference_audio: An optional array of audio references. Audio references require at least one
              image reference, and each clip must be between 3 and 15 seconds.

          references: An optional array of image references. Referenced images can be addressed in the
              prompt as [Image 1], [Image 2], and so on. See [our docs](/assets/inputs#images)
              on image inputs for more information.

          resolution: The output resolution. Requests with image references are capped at 720p.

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
        reference_audio: Iterable[text_to_video_create_params.Wan3ReferenceAudio] | Omit = omit,
        references: Iterable[text_to_video_create_params.Wan3Reference] | Omit = omit,
        reference_videos: Iterable[text_to_video_create_params.Wan3ReferenceVideo] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a text prompt.

        Args:
          prompt_text: A non-empty text prompt describing what should appear in the output.

          audio: Whether to generate audio with the video.

          duration: The number of seconds of duration for the output video.

          ratio: The resolution of the output video, as `<width>:<height>`. Keyframe
              image-to-video requests must use `auto_480p`, `auto_720p`, or `auto_1080p`
              because their aspect ratio follows the first frame.

          reference_audio: An optional array of audio references. The total combined duration must not
              exceed 15 seconds.

          references: An optional array of image references (up to 10). See
              [our docs](/assets/inputs#images) on image inputs for more information.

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
        prompt_text: str,
        duration: Union[Literal["auto"], int] | Omit = omit,
        ratio: Literal["640:360", "360:640", "1280:720", "720:1280", "1920:1080", "1080:1920", "3840:2160", "2160:3840"]
        | Omit = omit,
        references: Iterable[text_to_video_create_params.GeminiOmniFlash1_1Reference] | Omit = omit,
        reference_videos: Iterable[text_to_video_create_params.GeminiOmniFlash1_1ReferenceVideo] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a text prompt.

        Args:
          prompt_text: A non-empty text prompt describing the video to generate.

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
        reference_audio: Iterable[text_to_video_create_params.Wan3PrimeReferenceAudio] | Omit = omit,
        references: Iterable[text_to_video_create_params.Wan3PrimeReference] | Omit = omit,
        reference_videos: Iterable[text_to_video_create_params.Wan3PrimeReferenceVideo] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a text prompt.

        Args:
          prompt_text: A non-empty text prompt describing what should appear in the output.

          audio: Whether to generate audio with the video.

          duration: The number of seconds of duration for the output video.

          ratio: The resolution of the output video, as `<width>:<height>`. Keyframe
              image-to-video requests must use `auto_480p`, `auto_720p`, or `auto_1080p`
              because their aspect ratio follows the first frame.

          reference_audio: An optional array of audio references. The total combined duration must not
              exceed 15 seconds.

          references: An optional array of image references (up to 10). See
              [our docs](/assets/inputs#images) on image inputs for more information.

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
        This endpoint will start a new task to generate a video from a text prompt.

        Args:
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
        audio: bool | Omit = omit,
        draft: bool | Omit = omit,
        draft_task_id: str | Omit = omit,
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
        reference_audio: Iterable[text_to_video_create_params.Seedance2_5ReferenceAudio] | Omit = omit,
        references: Iterable[text_to_video_create_params.Seedance2_5Reference] | Omit = omit,
        reference_videos: Iterable[text_to_video_create_params.Seedance2_5ReferenceVideo] | Omit = omit,
        seed: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a text prompt.

        Args:
          audio: Whether to generate audio for the video. Defaults to `true`.

          draft: Generate a cheap 480p preview instead of a full-quality video. The returned task
              ID can later be enhanced to a 1080p video with the same content by passing it as
              `draftTaskId` to `text_to_video`. Drafts can be enhanced within 7 days of
              creation. Defaults to false.

          draft_task_id: The ID of a succeeded draft task to enhance to 1080p. The draft is regenerated
              with its original prompt, references, and settings, so no other generation
              fields may be provided.

          duration: Seconds of video to generate, or `auto` to let the model choose. `auto` is
              billed at the variant maximum up front; unused credits are refunded after the
              generation finishes. Defaults to 5.

          output_format: Container for the output video. `mov` keeps high colour precision for grading
              and compositing. Defaults to `mp4`. Draft mode only supports `mp4`.

          prompt_text: An optional text prompt up to 15000 characters describing what should appear in
              the output.

          ratio: The resolution of the output video. Seedance 2.5 supports 480p, 720p, 1080p, and
              4K. Defaults to `1280:720`.

          reference_audio: An optional array of audio references. The total combined duration must be less
              than 30 seconds.

          references: An optional array of image references (up to 30). See
              [our docs](/assets/inputs#images) on image inputs for more information.

          reference_videos: An optional array of video references. The combined duration across all video
              references must not exceed 30 seconds. See [our docs](/assets/inputs#videos) on
              video inputs for more information.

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
        prompt_text: str,
        duration: int | Omit = omit,
        ratio: Literal[
            "848:480",
            "480:848",
            "480:480",
            "640:480",
            "480:640",
            "720:480",
            "480:720",
            "1280:720",
            "720:1280",
            "720:720",
            "960:720",
            "720:960",
            "1088:720",
            "720:1088",
            "1904:1072",
            "1072:1904",
            "1424:1424",
            "1648:1232",
            "1232:1648",
            "1744:1152",
            "1152:1744",
        ]
        | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a text prompt.

        Args:
          prompt_text: A non-empty text prompt describing what should appear in the output.

          duration: The number of seconds of duration for the output video.

          ratio: The resolution of the output video. The 1080p sizes are rendered at 720p and
              upscaled.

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
        prompt_text: str,
        duration: int | Omit = omit,
        hdr: bool | Omit = omit,
        ratio: Literal[
            "1280:720",
            "720:1280",
            "940:940",
            "1460:624",
            "1920:1080",
            "1080:1920",
            "1440:1440",
            "2200:940",
            "3840:2160",
            "2160:3840",
            "2880:2880",
            "4396:1884",
            "auto_720p",
            "auto_1080p",
            "auto_4k",
        ]
        | Omit = omit,
        references: Iterable[text_to_video_create_params.Kling4Reference] | Omit = omit,
        reference_videos: Iterable[object] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a text prompt.

        Args:
          prompt_text: A text prompt describing what should happen in the video.

          duration: The duration of the output video in seconds.

          hdr: Generate 10-bit HDR output. Requires a 1080p or 4K ratio. Additional charges
              apply per output second. Defaults to false.

          ratio: The target output size. Use a pixel ratio such as `1280:720` or `auto_720p` /
              `auto_1080p` / `auto_4k` for adaptive framing.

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
        prompt_text: str,
        duration: Union[Literal["auto"], int] | Omit = omit,
        ratio: Literal["640:360", "360:640", "1280:720", "720:1280", "1920:1080", "1080:1920", "3840:2160", "2160:3840"]
        | Omit = omit,
        references: Iterable[text_to_video_create_params.GeminiOmniFlash1_2Reference] | Omit = omit,
        reference_videos: Iterable[text_to_video_create_params.GeminiOmniFlash1_2ReferenceVideo] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a text prompt.

        Args:
          prompt_text: A non-empty text prompt describing the video to generate.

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
        prompt_text: str,
        duration: int | Omit = omit,
        ratio: Literal["1280:720", "720:1280", "960:960", "1464:628", "auto_720p", "940:940", "1460:624"] | Omit = omit,
        references: Iterable[text_to_video_create_params.Kling4FlashReference] | Omit = omit,
        reference_videos: Iterable[text_to_video_create_params.Kling4FlashReferenceVideo] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a text prompt.

        Args:
          prompt_text: A text prompt describing what should happen in the video.

          duration: The duration of the output video in seconds.

          ratio: The output size, or auto_720p for adaptive framing. Legacy values 940:940 and
              1460:624 are accepted as aliases for 960:960 and 1464:628, respectively.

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
        prompt_text: str,
        duration: int | Omit = omit,
        ratio: Literal["adaptive", "21:9", "16:9", "4:3", "1:1", "3:4", "9:16"] | Omit = omit,
        reference_audio: Iterable[text_to_video_create_params.Hailuo3HighspeedReferenceAudio] | Omit = omit,
        references: Iterable[text_to_video_create_params.Hailuo3HighspeedReference] | Omit = omit,
        reference_videos: Iterable[text_to_video_create_params.Hailuo3HighspeedReferenceVideo] | Omit = omit,
        resolution: Literal["480p", "768p"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a text prompt.

        Args:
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
        prompt_text: str,
        duration: int | Omit = omit,
        ratio: Literal["21:9", "16:9", "4:3", "1:1", "3:4", "9:16"] | Omit = omit,
        reference_audio: Iterable[text_to_video_create_params.Hailuo3LiteReferenceAudio] | Omit = omit,
        references: Iterable[text_to_video_create_params.Hailuo3LiteReference] | Omit = omit,
        reference_videos: Iterable[text_to_video_create_params.Hailuo3LiteReferenceVideo] | Omit = omit,
        resolution: Literal["480p", "768p"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a text prompt.

        Args:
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
        reference_audio: Iterable[text_to_video_create_params.Seedance2_5FlashReferenceAudio] | Omit = omit,
        references: Iterable[text_to_video_create_params.Seedance2_5FlashReference] | Omit = omit,
        reference_videos: Iterable[text_to_video_create_params.Seedance2_5FlashReferenceVideo] | Omit = omit,
        seed: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a text prompt.

        Args:
          audio: Whether to generate audio for the video. Defaults to `true`.

          duration: Seconds of video to generate, or `auto` to let the model choose. `auto` is
              billed at the variant maximum up front; unused credits are refunded after the
              generation finishes. Defaults to 5.

          output_format: Container for the output video. `mov` keeps high colour precision for grading
              and compositing. Defaults to `mp4`.

          prompt_text: An optional text prompt up to 15000 characters describing what should appear in
              the output.

          ratio: The resolution of the output video. Seedance 2.5 Flash supports 480p and 720p.
              Defaults to `1280:720`.

          reference_audio: An optional array of audio references. The total combined duration must be less
              than 30 seconds.

          references: An optional array of image references (up to 10). See
              [our docs](/assets/inputs#images) on image inputs for more information.

          reference_videos: An optional array of video references. The combined duration across all video
              references must not exceed 30 seconds. See [our docs](/assets/inputs#videos) on
              video inputs for more information.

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
        reference_audio: Iterable[text_to_video_create_params.HappywanReferenceAudio] | Omit = omit,
        references: Iterable[text_to_video_create_params.HappywanReference] | Omit = omit,
        reference_videos: Iterable[text_to_video_create_params.HappywanReferenceVideo] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TextToVideoCreateResponse:
        """
        This endpoint will start a new task to generate a video from a text prompt.

        Args:
          prompt_text: A text prompt describing the output. Refer to inputs as Image 1, Video 1 or
              Audio 1, numbered in the order you add each type.

          audio: Whether to generate audio with the video.

          duration: The number of seconds of duration for the output video.

          ratio: The resolution of the output video, as `<width>:<height>`, or `auto_480p`,
              `auto_720p` or `auto_1080p` to follow the framing of the inputs at that quality
              tier.

          reference_audio: An optional array of audio references, each 2 to 45 seconds long. The combined
              duration across all audio references must not exceed 45 seconds.

          references: Images of characters, objects or styles to use in the video (up to 50). See
              [our docs](/assets/inputs#images) on image inputs for more information.

          reference_videos: An optional array of video references, each 2 to 45 seconds long. The combined
              duration across all video references must not exceed 45 seconds. See
              [our docs](/assets/inputs#videos) on video inputs for more information.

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
        reference_audio: Iterable[text_to_video_create_params.HappywanPrimeReferenceAudio] | Omit = omit,
        references: Iterable[text_to_video_create_params.HappywanPrimeReference] | Omit = omit,
        reference_videos: Iterable[text_to_video_create_params.HappywanPrimeReferenceVideo] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TextToVideoCreateResponse:
        """
        This endpoint will start a new task to generate a video from a text prompt.

        Args:
          prompt_text: A text prompt describing the output. Refer to inputs as Image 1, Video 1 or
              Audio 1, numbered in the order you add each type.

          audio: Whether to generate audio with the video.

          duration: The number of seconds of duration for the output video.

          ratio: The resolution of the output video, as `<width>:<height>`, or `auto_480p`,
              `auto_720p` or `auto_1080p` to follow the framing of the inputs at that quality
              tier.

          reference_audio: An optional array of audio references, each 2 to 45 seconds long. The combined
              duration across all audio references must not exceed 45 seconds.

          references: Images of characters, objects or styles to use in the video (up to 50). See
              [our docs](/assets/inputs#images) on image inputs for more information.

          reference_videos: An optional array of video references, each 2 to 45 seconds long. The combined
              duration across all video references must not exceed 45 seconds. See
              [our docs](/assets/inputs#videos) on video inputs for more information.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @required_args(
        ["duration", "model", "prompt_text", "ratio"],
        ["model", "prompt_text", "ratio"],
        ["model", "ratio"],
        ["model", "prompt_text"],
        ["model"],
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
        prompt_text: str | Omit = omit,
        ratio: Literal["1280:720", "720:1280"]
        | Literal["1280:720", "720:1280", "1080:1920", "1920:1080"]
        | Literal["3840:2160", "2160:3840", "2880:2880"]
        | Literal["adaptive", "21:9", "16:9", "4:3", "1:1", "3:4", "9:16"]
        | Literal[
            "1280:720",
            "720:1280",
            "960:960",
            "1108:832",
            "832:1108",
            "1920:1080",
            "1080:1920",
            "1440:1440",
            "1662:1248",
            "1248:1662",
        ]
        | Literal["1920:1080", "1440:1440", "1080:1920", "1280:720", "720:720", "720:1280"]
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
        | Literal["1:1", "16:9", "9:16", "4:3", "3:4", "3:2", "2:3"]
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
        | Literal[
            "848:480",
            "480:848",
            "480:480",
            "640:480",
            "480:640",
            "720:480",
            "480:720",
            "1280:720",
            "720:1280",
            "720:720",
            "960:720",
            "720:960",
            "1088:720",
            "720:1088",
            "1904:1072",
            "1072:1904",
            "1424:1424",
            "1648:1232",
            "1232:1648",
            "1744:1152",
            "1152:1744",
        ]
        | Literal[
            "1280:720",
            "720:1280",
            "940:940",
            "1460:624",
            "1920:1080",
            "1080:1920",
            "1440:1440",
            "2200:940",
            "3840:2160",
            "2160:3840",
            "2880:2880",
            "4396:1884",
            "auto_720p",
            "auto_1080p",
            "auto_4k",
        ]
        | Literal["1280:720", "720:1280", "960:960", "1464:628", "auto_720p", "940:940", "1460:624"]
        | Literal["21:9", "16:9", "4:3", "1:1", "3:4", "9:16"]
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
        content_moderation: text_to_video_create_params.Gen4_5ContentModeration | Omit = omit,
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
        provider_settings: text_to_video_create_params.KlingO3_4kProviderSettings
        | text_to_video_create_params.Kling3_0_4kProviderSettings
        | text_to_video_create_params.Kling3_0ProProviderSettings
        | text_to_video_create_params.Kling3_0StandardProviderSettings
        | text_to_video_create_params.KlingO3ProProviderSettings
        | text_to_video_create_params.KlingO3StandardProviderSettings
        | Omit = omit,
        reference_audio: Iterable[text_to_video_create_params.Hailuo3ReferenceAudio]
        | Iterable[text_to_video_create_params.Seedance2ReferenceAudio]
        | Iterable[text_to_video_create_params.Seedance2FastReferenceAudio]
        | Iterable[text_to_video_create_params.Seedance2MiniReferenceAudio]
        | Iterable[text_to_video_create_params.GrokImagine1_5ReferenceAudio]
        | Iterable[text_to_video_create_params.Wan3ReferenceAudio]
        | Iterable[text_to_video_create_params.Wan3PrimeReferenceAudio]
        | Iterable[text_to_video_create_params.Seedance2_5ReferenceAudio]
        | Iterable[text_to_video_create_params.Hailuo3HighspeedReferenceAudio]
        | Iterable[text_to_video_create_params.Hailuo3LiteReferenceAudio]
        | Iterable[text_to_video_create_params.Seedance2_5FlashReferenceAudio]
        | Iterable[text_to_video_create_params.HappywanReferenceAudio]
        | Iterable[text_to_video_create_params.HappywanPrimeReferenceAudio]
        | Omit = omit,
        references: Iterable[text_to_video_create_params.Hailuo3Reference]
        | Iterable[text_to_video_create_params.Seedance2Reference]
        | Iterable[text_to_video_create_params.Seedance2FastReference]
        | Iterable[text_to_video_create_params.Seedance2MiniReference]
        | Iterable[text_to_video_create_params.GrokImagine1_5Reference]
        | Iterable[text_to_video_create_params.Wan3Reference]
        | Iterable[text_to_video_create_params.GeminiOmniFlash1_1Reference]
        | Iterable[text_to_video_create_params.Wan3PrimeReference]
        | Iterable[text_to_video_create_params.Seedance2_5Reference]
        | Iterable[text_to_video_create_params.Kling4Reference]
        | Iterable[text_to_video_create_params.GeminiOmniFlash1_2Reference]
        | Iterable[text_to_video_create_params.Kling4FlashReference]
        | Iterable[text_to_video_create_params.Hailuo3HighspeedReference]
        | Iterable[text_to_video_create_params.Hailuo3LiteReference]
        | Iterable[text_to_video_create_params.Seedance2_5FlashReference]
        | Iterable[text_to_video_create_params.HappywanReference]
        | Iterable[text_to_video_create_params.HappywanPrimeReference]
        | Omit = omit,
        reference_videos: Iterable[text_to_video_create_params.Hailuo3ReferenceVideo]
        | Iterable[text_to_video_create_params.Seedance2ReferenceVideo]
        | Iterable[text_to_video_create_params.Seedance2FastReferenceVideo]
        | Iterable[text_to_video_create_params.Seedance2MiniReferenceVideo]
        | Iterable[text_to_video_create_params.Wan3ReferenceVideo]
        | Iterable[text_to_video_create_params.GeminiOmniFlash1_1ReferenceVideo]
        | Iterable[text_to_video_create_params.Wan3PrimeReferenceVideo]
        | Iterable[text_to_video_create_params.Seedance2_5ReferenceVideo]
        | Iterable[object]
        | Iterable[text_to_video_create_params.GeminiOmniFlash1_2ReferenceVideo]
        | Iterable[text_to_video_create_params.Kling4FlashReferenceVideo]
        | Iterable[text_to_video_create_params.Hailuo3HighspeedReferenceVideo]
        | Iterable[text_to_video_create_params.Hailuo3LiteReferenceVideo]
        | Iterable[text_to_video_create_params.Seedance2_5FlashReferenceVideo]
        | Iterable[text_to_video_create_params.HappywanReferenceVideo]
        | Iterable[text_to_video_create_params.HappywanPrimeReferenceVideo]
        | Omit = omit,
        resolution: Literal["768p", "2k", "768P", "2K"]
        | Literal["480p", "720p", "1080p"]
        | Literal["480p", "768p"]
        | Omit = omit,
        cfg_scale: float | Omit = omit,
        bitrate: Literal["standard", "high"] | Omit = omit,
        prompt_expansion_mode: Literal["disabled", "balanced", "quality"] | Omit = omit,
        draft: bool | Omit = omit,
        draft_task_id: str | Omit = omit,
        hdr: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        return await self._post(
            "/v1/text_to_video",
            body=await async_maybe_transform(
                {
                    "duration": duration,
                    "model": model,
                    "prompt_text": prompt_text,
                    "ratio": ratio,
                    "content_moderation": content_moderation,
                    "output_format": output_format,
                    "prores_profile": prores_profile,
                    "seed": seed,
                    "audio": audio,
                    "negative_prompt": negative_prompt,
                    "provider_settings": provider_settings,
                    "reference_audio": reference_audio,
                    "references": references,
                    "reference_videos": reference_videos,
                    "resolution": resolution,
                    "cfg_scale": cfg_scale,
                    "bitrate": bitrate,
                    "prompt_expansion_mode": prompt_expansion_mode,
                    "draft": draft,
                    "draft_task_id": draft_task_id,
                    "hdr": hdr,
                },
                text_to_video_create_params.TextToVideoCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=create_async_waitable_resource(TextToVideoCreateResponse, self._client),
        )


class TextToVideoResourceWithRawResponse:
    def __init__(self, text_to_video: TextToVideoResource) -> None:
        self._text_to_video = text_to_video

        self.create = to_raw_response_wrapper(
            text_to_video.create,
        )


class AsyncTextToVideoResourceWithRawResponse:
    def __init__(self, text_to_video: AsyncTextToVideoResource) -> None:
        self._text_to_video = text_to_video

        self.create = async_to_raw_response_wrapper(
            text_to_video.create,
        )


class TextToVideoResourceWithStreamingResponse:
    def __init__(self, text_to_video: TextToVideoResource) -> None:
        self._text_to_video = text_to_video

        self.create = to_streamed_response_wrapper(
            text_to_video.create,
        )


class AsyncTextToVideoResourceWithStreamingResponse:
    def __init__(self, text_to_video: AsyncTextToVideoResource) -> None:
        self._text_to_video = text_to_video

        self.create = async_to_streamed_response_wrapper(
            text_to_video.create,
        )
