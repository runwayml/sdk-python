# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union, Iterable
from typing_extensions import Literal, overload

import httpx

from ..types import video_to_video_create_params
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
from ..types.video_to_video_create_response import VideoToVideoCreateResponse

__all__ = ["VideoToVideoResource", "AsyncVideoToVideoResource"]


class VideoToVideoResource(SyncAPIResource):
    """These endpoints all kick off tasks to create generations."""

    @cached_property
    def with_raw_response(self) -> VideoToVideoResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/runwayml/sdk-python#accessing-raw-response-data-eg-headers
        """
        return VideoToVideoResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> VideoToVideoResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/runwayml/sdk-python#with_streaming_response
        """
        return VideoToVideoResourceWithStreamingResponse(self)

    @overload
    def create(
        self,
        *,
        model: Literal["aleph2"],
        video_uri: str,
        content_moderation: video_to_video_create_params.Variant0ContentModeration | Omit = omit,
        keyframes: Iterable[video_to_video_create_params.Variant0Keyframe] | Omit = omit,
        output_format: Literal["mp4", "prores", "png_sequence", "sdr_rec709_10bit"] | Omit = omit,
        prompt_text: str | Omit = omit,
        prores_profile: Literal["422", "4444", "422 Proxy", "422 LT", "422 HQ", "4444 XQ"] | Omit = omit,
        ratio: str | Omit = omit,
        seed: int | Omit = omit,
        target_aspect_ratio: Literal["16:9", "4:3", "3:2", "1:1", "2:3", "3:4", "9:16", "21:9"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a video.

        Args:
          video_uri: A HTTPS URL, Runway upload URI, or base64 data URI (e.g.
              `data:video/mp4;base64,...`, up to 5MB) containing an encoded video. See
              [our docs](/assets/inputs#videos) on video inputs for more information.

          content_moderation: Settings that affect the behavior of the content moderation system.

          keyframes: Timed guidance images placed at specific points in the input video. Up to 5
              keyframes.

          output_format: The container/encoding of the output. `mp4` (default) returns an H.264 .mp4.
              `prores` returns a ProRes .mov. `png_sequence` returns a .zip of PNG frames.
              `sdr_rec709_10bit` returns a 10-bit Rec.709 HEVC .mp4 for SDR grading pipelines.
              Non-mp4 formats incur an additional surcharge: 5 credits per second for `prores`
              and `png_sequence`, and 20 credits per second for `sdr_rec709_10bit` — 40
              credits per second when the output is larger than 4 megapixels — includes
              anything larger than 1440p, up through 4K.

          prompt_text: A non-empty and optional string describing what should appear in the output.

          prores_profile: The ProRes profile to use. Only valid when `outputFormat` is `prores`. Defaults
              to `4444`. Note: generated content contains no transparency — the alpha channel
              in `4444` / `4444 XQ` outputs is present but fully opaque; choose these tiers
              for 12-bit 4:4:4 color fidelity, not for mattes.

          seed: If unspecified, a random number is chosen. Varying the seed integer is a way to
              get different results for the same other request parameters. Using the same seed
              integer for an identical request will produce similar results.

          target_aspect_ratio: Target aspect ratio for expand/outpaint. Letterboxes the input video and
              keyframes before generation.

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
        prompt_text: str,
        prompt_video: str,
        provider_settings: video_to_video_create_params.KlingO3_4kProviderSettings | Omit = omit,
        references: Union[str, Iterable[video_to_video_create_params.KlingO3_4kReferencesPromptImage]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a video.

        Args:
          prompt_text: A text prompt describing what should appear in the output video.

          prompt_video: A HTTPS URL, Runway upload URI, or base64 data URI (e.g.
              `data:video/mp4;base64,...`, up to 5MB) containing an encoded video. See
              [our docs](/assets/inputs#videos) on video inputs for more information.

          provider_settings: Provider-specific settings for multishot video generation and video editing.

          references: An optional array of reference images (up to 4). See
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
        prompt_text: str,
        prompt_video: str,
        duration: int | Omit = omit,
        ratio: Literal["adaptive", "21:9", "16:9", "4:3", "1:1", "3:4", "9:16"] | Omit = omit,
        reference_audio: Iterable[video_to_video_create_params.Hailuo3ReferenceAudio] | Omit = omit,
        references: Iterable[video_to_video_create_params.Hailuo3Reference] | Omit = omit,
        reference_videos: Iterable[video_to_video_create_params.Hailuo3ReferenceVideo] | Omit = omit,
        resolution: Literal["768p", "2k", "768P", "2K"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a video.

        Args:
          prompt_text: A non-empty text prompt describing what should appear in the output.

          prompt_video: A HTTPS URL, Runway upload URI, or base64 data URI (e.g.
              `data:video/mp4;base64,...`, up to 5MB) containing an encoded video. See
              [our docs](/assets/inputs#videos) on video inputs for more information.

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
        model: Literal["klingO3_pro"],
        prompt_text: str,
        prompt_video: str,
        provider_settings: video_to_video_create_params.KlingO3ProProviderSettings | Omit = omit,
        references: Union[str, Iterable[video_to_video_create_params.KlingO3ProReferencesPromptImage]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a video.

        Args:
          prompt_text: A text prompt describing what should appear in the output video.

          prompt_video: A HTTPS URL, Runway upload URI, or base64 data URI (e.g.
              `data:video/mp4;base64,...`, up to 5MB) containing an encoded video. See
              [our docs](/assets/inputs#videos) on video inputs for more information.

          provider_settings: Provider-specific settings for multishot video generation and video editing.

          references: An optional array of reference images (up to 4). See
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
        prompt_text: str,
        prompt_video: str,
        provider_settings: video_to_video_create_params.KlingO3StandardProviderSettings | Omit = omit,
        references: Union[str, Iterable[video_to_video_create_params.KlingO3StandardReferencesPromptImage]]
        | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a video.

        Args:
          prompt_text: A text prompt describing what should appear in the output video.

          prompt_video: A HTTPS URL, Runway upload URI, or base64 data URI (e.g.
              `data:video/mp4;base64,...`, up to 5MB) containing an encoded video. See
              [our docs](/assets/inputs#videos) on video inputs for more information.

          provider_settings: Provider-specific settings for multishot video generation and video editing.

          references: An optional array of reference images (up to 4). See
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
        prompt_video: str,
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
        reference_audio: Iterable[video_to_video_create_params.Seedance2ReferenceAudio] | Omit = omit,
        references: Iterable[video_to_video_create_params.Seedance2Reference] | Omit = omit,
        reference_videos: Iterable[video_to_video_create_params.Seedance2ReferenceVideo] | Omit = omit,
        seed: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a video.

        Args:
          prompt_video: A HTTPS URL, Runway upload URI, or base64 data URI (e.g.
              `data:video/mp4;base64,...`, up to 5MB) containing an encoded video. See
              [our docs](/assets/inputs#videos) on video inputs for more information.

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
        prompt_video: str,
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
        reference_audio: Iterable[video_to_video_create_params.Seedance2FastReferenceAudio] | Omit = omit,
        references: Iterable[video_to_video_create_params.Seedance2FastReference] | Omit = omit,
        reference_videos: Iterable[video_to_video_create_params.Seedance2FastReferenceVideo] | Omit = omit,
        seed: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a video.

        Args:
          prompt_video: A HTTPS URL, Runway upload URI, or base64 data URI (e.g.
              `data:video/mp4;base64,...`, up to 5MB) containing an encoded video. See
              [our docs](/assets/inputs#videos) on video inputs for more information.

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
        prompt_video: str,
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
        reference_audio: Iterable[video_to_video_create_params.Seedance2MiniReferenceAudio] | Omit = omit,
        references: Iterable[video_to_video_create_params.Seedance2MiniReference] | Omit = omit,
        reference_videos: Iterable[video_to_video_create_params.Seedance2MiniReferenceVideo] | Omit = omit,
        seed: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a video.

        Args:
          prompt_video: A HTTPS URL, Runway upload URI, or base64 data URI (e.g.
              `data:video/mp4;base64,...`, up to 5MB) containing an encoded video. See
              [our docs](/assets/inputs#videos) on video inputs for more information.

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
        video_uri: str,
        references: Iterable[video_to_video_create_params.GeminiOmniFlashReference] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a video.

        Args:
          prompt_text: A non-empty instruction describing the edit to apply.

          video_uri: A HTTPS URL, Runway upload URI, or base64 data URI (e.g.
              `data:video/mp4;base64,...`, up to 5MB) containing an encoded video. See
              [our docs](/assets/inputs#videos) on video inputs for more information.

          references: An optional array of image references to guide the edit.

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
        video_uri: str,
        duration: Union[Literal["auto"], int] | Omit = omit,
        mode: Literal["reference", "extend", "edit"] | Omit = omit,
        ratio: Literal["640:360", "360:640", "1280:720", "720:1280", "1920:1080", "1080:1920", "3840:2160", "2160:3840"]
        | Omit = omit,
        references: Iterable[video_to_video_create_params.GeminiOmniFlash1_1Reference] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a video.

        Args:
          prompt_text: A non-empty prompt describing the output or extension.

          video_uri: A HTTPS URL, Runway upload URI, or base64 data URI (e.g.
              `data:video/mp4;base64,...`, up to 5MB) containing an encoded video. See
              [our docs](/assets/inputs#videos) on video inputs for more information.

          duration: The duration in seconds. In reference mode, this is the output video length. In
              extend mode, this is the amount of footage added to the input video. Use "auto"
              to let the model choose a duration.

          mode: How the input video is used. `reference` generates a new video guided by the
              input, `extend` continues it, and `edit` transforms it according to the prompt.

          ratio: The resolution and aspect ratio of the output video.

          references: An optional array of image references to guide the output.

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
        prompt_video: str,
        audio: bool | Omit = omit,
        draft: bool | Omit = omit,
        duration: Union[int, Literal["auto"]] | Omit = omit,
        mode: Literal["reference", "extend", "edit"] | Omit = omit,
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
        reference_audio: Iterable[video_to_video_create_params.Seedance2_5ReferenceAudio] | Omit = omit,
        references: Iterable[video_to_video_create_params.Seedance2_5Reference] | Omit = omit,
        reference_videos: Iterable[video_to_video_create_params.Seedance2_5ReferenceVideo] | Omit = omit,
        seed: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a video.

        Args:
          prompt_video: A HTTPS URL, Runway upload URI, or base64 data URI (e.g.
              `data:video/mp4;base64,...`, up to 5MB) containing an encoded video. See
              [our docs](/assets/inputs#videos) on video inputs for more information.

          audio: Whether to generate audio for the video.

          draft: Generate a cheap 480p preview instead of a full-quality video. The returned task
              ID can later be enhanced to a 1080p video with the same content by passing it as
              `draftTaskId` to `text_to_video`. Drafts can be enhanced within 7 days of
              creation. Defaults to false.

          duration: Seconds of video to generate, or `auto` to let the model choose. `auto` is
              billed at the variant maximum up front; unused credits are refunded after the
              generation finishes. Defaults to 5.

          mode: How the input video is used. `reference` (the default) generates a new video
              conditioned on the input video and accepts `duration` and `ratio`. `extend`
              continues the input video, requires `promptText`, and matches the input aspect
              ratio, so `ratio` may not be provided. `edit` modifies the input video in place,
              requires `promptText`, requires `duration: "auto"`, and does not accept `ratio`.

          output_format: Container for the output video. `mov` keeps high colour precision for grading
              and compositing. Defaults to `mp4`. Draft mode only supports `mp4`.

          prompt_text: An optional text prompt up to 15000 characters describing what should appear in
              the output.

          ratio: The resolution of the output video. Seedance 2.5 supports 480p, 720p, 1080p, and
              4K.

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
        model: Literal["kling_4"],
        prompt_text: str,
        video_uri: str,
        duration: int | Omit = omit,
        hdr: bool | Omit = omit,
        prompt_image: Union[str, Iterable[object]] | Omit = omit,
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
        references: Iterable[video_to_video_create_params.Kling4Reference] | Omit = omit,
        reference_videos: Iterable[object] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a video.

        Args:
          prompt_text: A text prompt describing how to edit the video.

          video_uri: A HTTPS URL, Runway upload URI, or base64 data URI (e.g.
              `data:video/mp4;base64,...`, up to 5MB) containing an encoded video. See
              [our docs](/assets/inputs#videos) on video inputs for more information.

          duration: The duration of the edited video in seconds.

          hdr: Generate 10-bit HDR output. Requires a 1080p or 4K ratio. Additional charges
              apply per output second. Defaults to false.

          prompt_image: Optional first, middle, and last frames guiding the edit. Middle or last frames
              can be provided without a first frame.

          ratio: The target output size. Use a pixel ratio such as `1280:720` or `auto_720p` /
              `auto_1080p` / `auto_4k` for adaptive framing.

          references: Images of characters, objects or styles to use in the video. Up to 10 images in
              total, frames included.

          reference_videos: Up to 4 videos whose style, motion or camera work should guide the output,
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
        video_uri: str,
        duration: Union[Literal["auto"], int] | Omit = omit,
        mode: Literal["reference", "extend", "edit"] | Omit = omit,
        ratio: Literal["640:360", "360:640", "1280:720", "720:1280", "1920:1080", "1080:1920", "3840:2160", "2160:3840"]
        | Omit = omit,
        references: Iterable[video_to_video_create_params.GeminiOmniFlash1_2Reference] | Omit = omit,
        resolution: Literal["360p", "720p", "1080p", "4k"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a video.

        Args:
          prompt_text: A non-empty prompt describing the output or extension.

          video_uri: A HTTPS URL, Runway upload URI, or base64 data URI (e.g.
              `data:video/mp4;base64,...`, up to 5MB) containing an encoded video. See
              [our docs](/assets/inputs#videos) on video inputs for more information.

          duration: The duration in seconds. In reference mode, this is the output video length. In
              extend mode, this is the amount of footage added to the input video. Use "auto"
              to let the model choose a duration.

          mode: How the input video is used. `reference` generates a new video guided by the
              input, `extend` continues it, and `edit` transforms it according to the prompt.

          ratio: The resolution and aspect ratio of the output video.

          references: An optional array of image references to guide the output.

          resolution: The output resolution when editing or extending a video. In reference mode, use
              ratio instead.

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
        video_uri: str,
        duration: int | Omit = omit,
        ratio: Literal["1280:720", "720:1280", "960:960", "1464:628", "auto_720p", "940:940", "1460:624"] | Omit = omit,
        references: Iterable[video_to_video_create_params.Kling4FlashReference] | Omit = omit,
        reference_videos: Iterable[video_to_video_create_params.Kling4FlashReferenceVideo] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a video.

        Args:
          prompt_text: A text prompt describing what should happen in the video.

          video_uri: A HTTPS URL, Runway upload URI, or base64 data URI (e.g.
              `data:video/mp4;base64,...`, up to 5MB) containing an encoded video. See
              [our docs](/assets/inputs#videos) on video inputs for more information.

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
        prompt_video: str,
        duration: int | Omit = omit,
        ratio: Literal["adaptive", "21:9", "16:9", "4:3", "1:1", "3:4", "9:16"] | Omit = omit,
        reference_audio: Iterable[video_to_video_create_params.Hailuo3HighspeedReferenceAudio] | Omit = omit,
        references: Iterable[video_to_video_create_params.Hailuo3HighspeedReference] | Omit = omit,
        reference_videos: Iterable[video_to_video_create_params.Hailuo3HighspeedReferenceVideo] | Omit = omit,
        resolution: Literal["480p", "768p"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a video.

        Args:
          prompt_text: The text prompt describing the output video.

          prompt_video: A HTTPS URL, Runway upload URI, or base64 data URI (e.g.
              `data:video/mp4;base64,...`, up to 5MB) containing an encoded video. See
              [our docs](/assets/inputs#videos) on video inputs for more information.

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
        prompt_video: str,
        duration: int | Omit = omit,
        ratio: Literal["21:9", "16:9", "4:3", "1:1", "3:4", "9:16"] | Omit = omit,
        reference_audio: Iterable[video_to_video_create_params.Hailuo3LiteReferenceAudio] | Omit = omit,
        references: Iterable[video_to_video_create_params.Hailuo3LiteReference] | Omit = omit,
        reference_videos: Iterable[video_to_video_create_params.Hailuo3LiteReferenceVideo] | Omit = omit,
        resolution: Literal["480p", "768p"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a video.

        Args:
          prompt_text: The text prompt describing the output video.

          prompt_video: A HTTPS URL, Runway upload URI, or base64 data URI (e.g.
              `data:video/mp4;base64,...`, up to 5MB) containing an encoded video. See
              [our docs](/assets/inputs#videos) on video inputs for more information.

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
        prompt_video: str,
        audio: bool | Omit = omit,
        duration: Union[int, Literal["auto"]] | Omit = omit,
        mode: Literal["reference", "extend", "edit"] | Omit = omit,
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
        reference_audio: Iterable[video_to_video_create_params.Seedance2_5FlashReferenceAudio] | Omit = omit,
        references: Iterable[video_to_video_create_params.Seedance2_5FlashReference] | Omit = omit,
        reference_videos: Iterable[video_to_video_create_params.Seedance2_5FlashReferenceVideo] | Omit = omit,
        seed: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a video.

        Args:
          prompt_video: A HTTPS URL, Runway upload URI, or base64 data URI (e.g.
              `data:video/mp4;base64,...`, up to 5MB) containing an encoded video. See
              [our docs](/assets/inputs#videos) on video inputs for more information.

          audio: Whether to generate audio for the video.

          duration: Seconds of video to generate, or `auto` to let the model choose. `auto` is
              billed at the variant maximum up front; unused credits are refunded after the
              generation finishes. Defaults to 5.

          mode: How the input video is used. `reference` (the default) generates a new video
              conditioned on the input video and accepts `duration` and `ratio`. `extend`
              continues the input video, requires `promptText`, and matches the input aspect
              ratio, so `ratio` may not be provided. `edit` modifies the input video in place,
              requires `promptText`, requires `duration: "auto"`, and does not accept `ratio`.

          output_format: Container for the output video. `mov` keeps high colour precision for grading
              and compositing. Defaults to `mp4`.

          prompt_text: An optional text prompt up to 15000 characters describing what should appear in
              the output.

          ratio: The resolution of the output video. Seedance 2.5 Flash supports 480p and 720p.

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
        prompt_video: str,
        audio: bool | Omit = omit,
        duration: int | Omit = omit,
        mode: Literal["reference", "edit", "extend"] | Omit = omit,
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
        reference_audio: Iterable[video_to_video_create_params.HappywanReferenceAudio] | Omit = omit,
        references: Iterable[video_to_video_create_params.HappywanReference] | Omit = omit,
        reference_videos: Iterable[video_to_video_create_params.HappywanReferenceVideo] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> VideoToVideoCreateResponse:
        """
        This endpoint will start a new task to generate a video from a video.

        Args:
          prompt_text: A text prompt describing the output. Refer to inputs as Image 1, Video 1 or
              Audio 1, numbered in the order you add each type.

          prompt_video: A HTTPS URL, Runway upload URI, or base64 data URI (e.g.
              `data:video/mp4;base64,...`, up to 5MB) containing an encoded video. See
              [our docs](/assets/inputs#videos) on video inputs for more information.

          audio: Whether to generate audio with the video.

          duration: The number of seconds of duration for the output video. May not be provided when
              `mode` is `edit`.

          mode: How the input video is used. `reference` (the default) generates a new video
              with the input video as context, beside any other references. `edit` changes the
              input video in place: the output follows its length and framing, so `duration`
              may not be provided and `ratio` only picks the quality tier (`auto_480p`,
              `auto_720p` or `auto_1080p`). `extend` generates new footage before or after the
              input video, as the prompt says, for `duration` seconds; it follows the input's
              framing, so `ratio` only picks the quality tier, and it takes no other
              references.

          ratio: The resolution of the output video, as `<width>:<height>`, or `auto_480p`,
              `auto_720p` or `auto_1080p` to follow the framing of the inputs at that quality
              tier. When `mode` is `edit` or `extend`, only `auto_480p`, `auto_720p`, or
              `auto_1080p` may be provided.

          reference_audio: An optional array of audio references, each 2 to 45 seconds long. The combined
              duration across all audio references must not exceed 45 seconds. Not allowed
              when `mode` is `extend`.

          references: Images of characters, objects or styles to use in the video (up to 50). See
              [our docs](/assets/inputs#images) on image inputs for more information. Not
              allowed when `mode` is `extend`.

          reference_videos: An optional array of video references, each 2 to 45 seconds long. The combined
              duration across all video references must not exceed 45 seconds. See
              [our docs](/assets/inputs#videos) on video inputs for more information. Only
              allowed when `mode` is `reference`.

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
        prompt_video: str,
        audio: bool | Omit = omit,
        duration: int | Omit = omit,
        mode: Literal["reference", "edit", "extend"] | Omit = omit,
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
        reference_audio: Iterable[video_to_video_create_params.HappywanPrimeReferenceAudio] | Omit = omit,
        references: Iterable[video_to_video_create_params.HappywanPrimeReference] | Omit = omit,
        reference_videos: Iterable[video_to_video_create_params.HappywanPrimeReferenceVideo] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> VideoToVideoCreateResponse:
        """
        This endpoint will start a new task to generate a video from a video.

        Args:
          prompt_text: A text prompt describing the output. Refer to inputs as Image 1, Video 1 or
              Audio 1, numbered in the order you add each type.

          prompt_video: A HTTPS URL, Runway upload URI, or base64 data URI (e.g.
              `data:video/mp4;base64,...`, up to 5MB) containing an encoded video. See
              [our docs](/assets/inputs#videos) on video inputs for more information.

          audio: Whether to generate audio with the video.

          duration: The number of seconds of duration for the output video. May not be provided when
              `mode` is `edit`.

          mode: How the input video is used. `reference` (the default) generates a new video
              with the input video as context, beside any other references. `edit` changes the
              input video in place: the output follows its length and framing, so `duration`
              may not be provided and `ratio` only picks the quality tier (`auto_480p`,
              `auto_720p` or `auto_1080p`). `extend` generates new footage before or after the
              input video, as the prompt says, for `duration` seconds; it follows the input's
              framing, so `ratio` only picks the quality tier, and it takes no other
              references.

          ratio: The resolution of the output video, as `<width>:<height>`, or `auto_480p`,
              `auto_720p` or `auto_1080p` to follow the framing of the inputs at that quality
              tier. When `mode` is `edit` or `extend`, only `auto_480p`, `auto_720p`, or
              `auto_1080p` may be provided.

          reference_audio: An optional array of audio references, each 2 to 45 seconds long. The combined
              duration across all audio references must not exceed 45 seconds. Not allowed
              when `mode` is `extend`.

          references: Images of characters, objects or styles to use in the video (up to 50). See
              [our docs](/assets/inputs#images) on image inputs for more information. Not
              allowed when `mode` is `extend`.

          reference_videos: An optional array of video references, each 2 to 45 seconds long. The combined
              duration across all video references must not exceed 45 seconds. See
              [our docs](/assets/inputs#videos) on video inputs for more information. Only
              allowed when `mode` is `reference`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @required_args(
        ["model", "video_uri"],
        ["model", "prompt_text", "prompt_video"],
        ["model", "prompt_video"],
        ["model", "prompt_text", "video_uri"],
    )
    def create(
        self,
        *,
        model: Literal["aleph2"]
        | Literal["klingO3_4k"]
        | Literal["hailuo3"]
        | Literal["klingO3_pro"]
        | Literal["klingO3_standard"]
        | Literal["seedance2"]
        | Literal["seedance2_fast"]
        | Literal["seedance2_mini"]
        | Literal["gemini_omni_flash"]
        | Literal["gemini_omni_flash_1.1"]
        | Literal["seedance2_5"]
        | Literal["kling_4"]
        | Literal["gemini_omni_flash_1.2"]
        | Literal["kling_4_flash"]
        | Literal["hailuo3_highspeed"]
        | Literal["hailuo3_lite"]
        | Literal["seedance2_5_flash"]
        | Literal["happywan"]
        | Literal["happywan_prime"],
        video_uri: str | Omit = omit,
        content_moderation: video_to_video_create_params.Variant0ContentModeration | Omit = omit,
        keyframes: Iterable[video_to_video_create_params.Variant0Keyframe] | Omit = omit,
        output_format: Literal["mp4", "prores", "png_sequence", "sdr_rec709_10bit"]
        | Literal["mp4", "mov"]
        | Omit = omit,
        prompt_text: str | Omit = omit,
        prores_profile: Literal["422", "4444", "422 Proxy", "422 LT", "422 HQ", "4444 XQ"] | Omit = omit,
        ratio: str
        | Literal["adaptive", "21:9", "16:9", "4:3", "1:1", "3:4", "9:16"]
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
        seed: int | Omit = omit,
        target_aspect_ratio: Literal["16:9", "4:3", "3:2", "1:1", "2:3", "3:4", "9:16", "21:9"] | Omit = omit,
        prompt_video: str | Omit = omit,
        provider_settings: video_to_video_create_params.KlingO3_4kProviderSettings
        | video_to_video_create_params.KlingO3ProProviderSettings
        | video_to_video_create_params.KlingO3StandardProviderSettings
        | Omit = omit,
        references: Union[str, Iterable[video_to_video_create_params.KlingO3_4kReferencesPromptImage]]
        | Iterable[video_to_video_create_params.Hailuo3Reference]
        | Union[str, Iterable[video_to_video_create_params.KlingO3ProReferencesPromptImage]]
        | Union[str, Iterable[video_to_video_create_params.KlingO3StandardReferencesPromptImage]]
        | Iterable[video_to_video_create_params.Seedance2Reference]
        | Iterable[video_to_video_create_params.Seedance2FastReference]
        | Iterable[video_to_video_create_params.Seedance2MiniReference]
        | Iterable[video_to_video_create_params.GeminiOmniFlashReference]
        | Iterable[video_to_video_create_params.GeminiOmniFlash1_1Reference]
        | Iterable[video_to_video_create_params.Seedance2_5Reference]
        | Iterable[video_to_video_create_params.Kling4Reference]
        | Iterable[video_to_video_create_params.GeminiOmniFlash1_2Reference]
        | Iterable[video_to_video_create_params.Kling4FlashReference]
        | Iterable[video_to_video_create_params.Hailuo3HighspeedReference]
        | Iterable[video_to_video_create_params.Hailuo3LiteReference]
        | Iterable[video_to_video_create_params.Seedance2_5FlashReference]
        | Iterable[video_to_video_create_params.HappywanReference]
        | Iterable[video_to_video_create_params.HappywanPrimeReference]
        | Omit = omit,
        duration: int | Union[int, Literal["auto"]] | Union[Literal["auto"], int] | Omit = omit,
        reference_audio: Iterable[video_to_video_create_params.Hailuo3ReferenceAudio]
        | Iterable[video_to_video_create_params.Seedance2ReferenceAudio]
        | Iterable[video_to_video_create_params.Seedance2FastReferenceAudio]
        | Iterable[video_to_video_create_params.Seedance2MiniReferenceAudio]
        | Iterable[video_to_video_create_params.Seedance2_5ReferenceAudio]
        | Iterable[video_to_video_create_params.Hailuo3HighspeedReferenceAudio]
        | Iterable[video_to_video_create_params.Hailuo3LiteReferenceAudio]
        | Iterable[video_to_video_create_params.Seedance2_5FlashReferenceAudio]
        | Iterable[video_to_video_create_params.HappywanReferenceAudio]
        | Iterable[video_to_video_create_params.HappywanPrimeReferenceAudio]
        | Omit = omit,
        reference_videos: Iterable[video_to_video_create_params.Hailuo3ReferenceVideo]
        | Iterable[video_to_video_create_params.Seedance2ReferenceVideo]
        | Iterable[video_to_video_create_params.Seedance2FastReferenceVideo]
        | Iterable[video_to_video_create_params.Seedance2MiniReferenceVideo]
        | Iterable[video_to_video_create_params.Seedance2_5ReferenceVideo]
        | Iterable[object]
        | Iterable[video_to_video_create_params.Kling4FlashReferenceVideo]
        | Iterable[video_to_video_create_params.Hailuo3HighspeedReferenceVideo]
        | Iterable[video_to_video_create_params.Hailuo3LiteReferenceVideo]
        | Iterable[video_to_video_create_params.Seedance2_5FlashReferenceVideo]
        | Iterable[video_to_video_create_params.HappywanReferenceVideo]
        | Iterable[video_to_video_create_params.HappywanPrimeReferenceVideo]
        | Omit = omit,
        resolution: Literal["768p", "2k", "768P", "2K"]
        | Literal["360p", "720p", "1080p", "4k"]
        | Literal["480p", "768p"]
        | Omit = omit,
        audio: bool | Omit = omit,
        bitrate: Literal["standard", "high"] | Omit = omit,
        mode: Literal["reference", "extend", "edit"] | Literal["reference", "edit", "extend"] | Omit = omit,
        draft: bool | Omit = omit,
        hdr: bool | Omit = omit,
        prompt_image: Union[str, Iterable[object]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> NewTaskCreatedResponse:
        return self._post(
            "/v1/video_to_video",
            body=maybe_transform(
                {
                    "model": model,
                    "video_uri": video_uri,
                    "content_moderation": content_moderation,
                    "keyframes": keyframes,
                    "output_format": output_format,
                    "prompt_text": prompt_text,
                    "prores_profile": prores_profile,
                    "ratio": ratio,
                    "seed": seed,
                    "target_aspect_ratio": target_aspect_ratio,
                    "prompt_video": prompt_video,
                    "provider_settings": provider_settings,
                    "references": references,
                    "duration": duration,
                    "reference_audio": reference_audio,
                    "reference_videos": reference_videos,
                    "resolution": resolution,
                    "audio": audio,
                    "bitrate": bitrate,
                    "mode": mode,
                    "draft": draft,
                    "hdr": hdr,
                    "prompt_image": prompt_image,
                },
                video_to_video_create_params.VideoToVideoCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=create_waitable_resource(VideoToVideoCreateResponse, self._client),
        )


class AsyncVideoToVideoResource(AsyncAPIResource):
    """These endpoints all kick off tasks to create generations."""

    @cached_property
    def with_raw_response(self) -> AsyncVideoToVideoResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/runwayml/sdk-python#accessing-raw-response-data-eg-headers
        """
        return AsyncVideoToVideoResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncVideoToVideoResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/runwayml/sdk-python#with_streaming_response
        """
        return AsyncVideoToVideoResourceWithStreamingResponse(self)

    @overload
    async def create(
        self,
        *,
        model: Literal["aleph2"],
        video_uri: str,
        content_moderation: video_to_video_create_params.Variant0ContentModeration | Omit = omit,
        keyframes: Iterable[video_to_video_create_params.Variant0Keyframe] | Omit = omit,
        output_format: Literal["mp4", "prores", "png_sequence", "sdr_rec709_10bit"] | Omit = omit,
        prompt_text: str | Omit = omit,
        prores_profile: Literal["422", "4444", "422 Proxy", "422 LT", "422 HQ", "4444 XQ"] | Omit = omit,
        ratio: str | Omit = omit,
        seed: int | Omit = omit,
        target_aspect_ratio: Literal["16:9", "4:3", "3:2", "1:1", "2:3", "3:4", "9:16", "21:9"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a video.

        Args:
          video_uri: A HTTPS URL, Runway upload URI, or base64 data URI (e.g.
              `data:video/mp4;base64,...`, up to 5MB) containing an encoded video. See
              [our docs](/assets/inputs#videos) on video inputs for more information.

          content_moderation: Settings that affect the behavior of the content moderation system.

          keyframes: Timed guidance images placed at specific points in the input video. Up to 5
              keyframes.

          output_format: The container/encoding of the output. `mp4` (default) returns an H.264 .mp4.
              `prores` returns a ProRes .mov. `png_sequence` returns a .zip of PNG frames.
              `sdr_rec709_10bit` returns a 10-bit Rec.709 HEVC .mp4 for SDR grading pipelines.
              Non-mp4 formats incur an additional surcharge: 5 credits per second for `prores`
              and `png_sequence`, and 20 credits per second for `sdr_rec709_10bit` — 40
              credits per second when the output is larger than 4 megapixels — includes
              anything larger than 1440p, up through 4K.

          prompt_text: A non-empty and optional string describing what should appear in the output.

          prores_profile: The ProRes profile to use. Only valid when `outputFormat` is `prores`. Defaults
              to `4444`. Note: generated content contains no transparency — the alpha channel
              in `4444` / `4444 XQ` outputs is present but fully opaque; choose these tiers
              for 12-bit 4:4:4 color fidelity, not for mattes.

          seed: If unspecified, a random number is chosen. Varying the seed integer is a way to
              get different results for the same other request parameters. Using the same seed
              integer for an identical request will produce similar results.

          target_aspect_ratio: Target aspect ratio for expand/outpaint. Letterboxes the input video and
              keyframes before generation.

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
        prompt_text: str,
        prompt_video: str,
        provider_settings: video_to_video_create_params.KlingO3_4kProviderSettings | Omit = omit,
        references: Union[str, Iterable[video_to_video_create_params.KlingO3_4kReferencesPromptImage]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a video.

        Args:
          prompt_text: A text prompt describing what should appear in the output video.

          prompt_video: A HTTPS URL, Runway upload URI, or base64 data URI (e.g.
              `data:video/mp4;base64,...`, up to 5MB) containing an encoded video. See
              [our docs](/assets/inputs#videos) on video inputs for more information.

          provider_settings: Provider-specific settings for multishot video generation and video editing.

          references: An optional array of reference images (up to 4). See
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
        prompt_text: str,
        prompt_video: str,
        duration: int | Omit = omit,
        ratio: Literal["adaptive", "21:9", "16:9", "4:3", "1:1", "3:4", "9:16"] | Omit = omit,
        reference_audio: Iterable[video_to_video_create_params.Hailuo3ReferenceAudio] | Omit = omit,
        references: Iterable[video_to_video_create_params.Hailuo3Reference] | Omit = omit,
        reference_videos: Iterable[video_to_video_create_params.Hailuo3ReferenceVideo] | Omit = omit,
        resolution: Literal["768p", "2k", "768P", "2K"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a video.

        Args:
          prompt_text: A non-empty text prompt describing what should appear in the output.

          prompt_video: A HTTPS URL, Runway upload URI, or base64 data URI (e.g.
              `data:video/mp4;base64,...`, up to 5MB) containing an encoded video. See
              [our docs](/assets/inputs#videos) on video inputs for more information.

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
        model: Literal["klingO3_pro"],
        prompt_text: str,
        prompt_video: str,
        provider_settings: video_to_video_create_params.KlingO3ProProviderSettings | Omit = omit,
        references: Union[str, Iterable[video_to_video_create_params.KlingO3ProReferencesPromptImage]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a video.

        Args:
          prompt_text: A text prompt describing what should appear in the output video.

          prompt_video: A HTTPS URL, Runway upload URI, or base64 data URI (e.g.
              `data:video/mp4;base64,...`, up to 5MB) containing an encoded video. See
              [our docs](/assets/inputs#videos) on video inputs for more information.

          provider_settings: Provider-specific settings for multishot video generation and video editing.

          references: An optional array of reference images (up to 4). See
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
        prompt_text: str,
        prompt_video: str,
        provider_settings: video_to_video_create_params.KlingO3StandardProviderSettings | Omit = omit,
        references: Union[str, Iterable[video_to_video_create_params.KlingO3StandardReferencesPromptImage]]
        | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a video.

        Args:
          prompt_text: A text prompt describing what should appear in the output video.

          prompt_video: A HTTPS URL, Runway upload URI, or base64 data URI (e.g.
              `data:video/mp4;base64,...`, up to 5MB) containing an encoded video. See
              [our docs](/assets/inputs#videos) on video inputs for more information.

          provider_settings: Provider-specific settings for multishot video generation and video editing.

          references: An optional array of reference images (up to 4). See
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
        prompt_video: str,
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
        reference_audio: Iterable[video_to_video_create_params.Seedance2ReferenceAudio] | Omit = omit,
        references: Iterable[video_to_video_create_params.Seedance2Reference] | Omit = omit,
        reference_videos: Iterable[video_to_video_create_params.Seedance2ReferenceVideo] | Omit = omit,
        seed: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a video.

        Args:
          prompt_video: A HTTPS URL, Runway upload URI, or base64 data URI (e.g.
              `data:video/mp4;base64,...`, up to 5MB) containing an encoded video. See
              [our docs](/assets/inputs#videos) on video inputs for more information.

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
        prompt_video: str,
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
        reference_audio: Iterable[video_to_video_create_params.Seedance2FastReferenceAudio] | Omit = omit,
        references: Iterable[video_to_video_create_params.Seedance2FastReference] | Omit = omit,
        reference_videos: Iterable[video_to_video_create_params.Seedance2FastReferenceVideo] | Omit = omit,
        seed: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a video.

        Args:
          prompt_video: A HTTPS URL, Runway upload URI, or base64 data URI (e.g.
              `data:video/mp4;base64,...`, up to 5MB) containing an encoded video. See
              [our docs](/assets/inputs#videos) on video inputs for more information.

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
        prompt_video: str,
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
        reference_audio: Iterable[video_to_video_create_params.Seedance2MiniReferenceAudio] | Omit = omit,
        references: Iterable[video_to_video_create_params.Seedance2MiniReference] | Omit = omit,
        reference_videos: Iterable[video_to_video_create_params.Seedance2MiniReferenceVideo] | Omit = omit,
        seed: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a video.

        Args:
          prompt_video: A HTTPS URL, Runway upload URI, or base64 data URI (e.g.
              `data:video/mp4;base64,...`, up to 5MB) containing an encoded video. See
              [our docs](/assets/inputs#videos) on video inputs for more information.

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
        video_uri: str,
        references: Iterable[video_to_video_create_params.GeminiOmniFlashReference] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a video.

        Args:
          prompt_text: A non-empty instruction describing the edit to apply.

          video_uri: A HTTPS URL, Runway upload URI, or base64 data URI (e.g.
              `data:video/mp4;base64,...`, up to 5MB) containing an encoded video. See
              [our docs](/assets/inputs#videos) on video inputs for more information.

          references: An optional array of image references to guide the edit.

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
        video_uri: str,
        duration: Union[Literal["auto"], int] | Omit = omit,
        mode: Literal["reference", "extend", "edit"] | Omit = omit,
        ratio: Literal["640:360", "360:640", "1280:720", "720:1280", "1920:1080", "1080:1920", "3840:2160", "2160:3840"]
        | Omit = omit,
        references: Iterable[video_to_video_create_params.GeminiOmniFlash1_1Reference] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a video.

        Args:
          prompt_text: A non-empty prompt describing the output or extension.

          video_uri: A HTTPS URL, Runway upload URI, or base64 data URI (e.g.
              `data:video/mp4;base64,...`, up to 5MB) containing an encoded video. See
              [our docs](/assets/inputs#videos) on video inputs for more information.

          duration: The duration in seconds. In reference mode, this is the output video length. In
              extend mode, this is the amount of footage added to the input video. Use "auto"
              to let the model choose a duration.

          mode: How the input video is used. `reference` generates a new video guided by the
              input, `extend` continues it, and `edit` transforms it according to the prompt.

          ratio: The resolution and aspect ratio of the output video.

          references: An optional array of image references to guide the output.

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
        prompt_video: str,
        audio: bool | Omit = omit,
        draft: bool | Omit = omit,
        duration: Union[int, Literal["auto"]] | Omit = omit,
        mode: Literal["reference", "extend", "edit"] | Omit = omit,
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
        reference_audio: Iterable[video_to_video_create_params.Seedance2_5ReferenceAudio] | Omit = omit,
        references: Iterable[video_to_video_create_params.Seedance2_5Reference] | Omit = omit,
        reference_videos: Iterable[video_to_video_create_params.Seedance2_5ReferenceVideo] | Omit = omit,
        seed: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a video.

        Args:
          prompt_video: A HTTPS URL, Runway upload URI, or base64 data URI (e.g.
              `data:video/mp4;base64,...`, up to 5MB) containing an encoded video. See
              [our docs](/assets/inputs#videos) on video inputs for more information.

          audio: Whether to generate audio for the video.

          draft: Generate a cheap 480p preview instead of a full-quality video. The returned task
              ID can later be enhanced to a 1080p video with the same content by passing it as
              `draftTaskId` to `text_to_video`. Drafts can be enhanced within 7 days of
              creation. Defaults to false.

          duration: Seconds of video to generate, or `auto` to let the model choose. `auto` is
              billed at the variant maximum up front; unused credits are refunded after the
              generation finishes. Defaults to 5.

          mode: How the input video is used. `reference` (the default) generates a new video
              conditioned on the input video and accepts `duration` and `ratio`. `extend`
              continues the input video, requires `promptText`, and matches the input aspect
              ratio, so `ratio` may not be provided. `edit` modifies the input video in place,
              requires `promptText`, requires `duration: "auto"`, and does not accept `ratio`.

          output_format: Container for the output video. `mov` keeps high colour precision for grading
              and compositing. Defaults to `mp4`. Draft mode only supports `mp4`.

          prompt_text: An optional text prompt up to 15000 characters describing what should appear in
              the output.

          ratio: The resolution of the output video. Seedance 2.5 supports 480p, 720p, 1080p, and
              4K.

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
        model: Literal["kling_4"],
        prompt_text: str,
        video_uri: str,
        duration: int | Omit = omit,
        hdr: bool | Omit = omit,
        prompt_image: Union[str, Iterable[object]] | Omit = omit,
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
        references: Iterable[video_to_video_create_params.Kling4Reference] | Omit = omit,
        reference_videos: Iterable[object] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a video.

        Args:
          prompt_text: A text prompt describing how to edit the video.

          video_uri: A HTTPS URL, Runway upload URI, or base64 data URI (e.g.
              `data:video/mp4;base64,...`, up to 5MB) containing an encoded video. See
              [our docs](/assets/inputs#videos) on video inputs for more information.

          duration: The duration of the edited video in seconds.

          hdr: Generate 10-bit HDR output. Requires a 1080p or 4K ratio. Additional charges
              apply per output second. Defaults to false.

          prompt_image: Optional first, middle, and last frames guiding the edit. Middle or last frames
              can be provided without a first frame.

          ratio: The target output size. Use a pixel ratio such as `1280:720` or `auto_720p` /
              `auto_1080p` / `auto_4k` for adaptive framing.

          references: Images of characters, objects or styles to use in the video. Up to 10 images in
              total, frames included.

          reference_videos: Up to 4 videos whose style, motion or camera work should guide the output,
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
        video_uri: str,
        duration: Union[Literal["auto"], int] | Omit = omit,
        mode: Literal["reference", "extend", "edit"] | Omit = omit,
        ratio: Literal["640:360", "360:640", "1280:720", "720:1280", "1920:1080", "1080:1920", "3840:2160", "2160:3840"]
        | Omit = omit,
        references: Iterable[video_to_video_create_params.GeminiOmniFlash1_2Reference] | Omit = omit,
        resolution: Literal["360p", "720p", "1080p", "4k"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a video.

        Args:
          prompt_text: A non-empty prompt describing the output or extension.

          video_uri: A HTTPS URL, Runway upload URI, or base64 data URI (e.g.
              `data:video/mp4;base64,...`, up to 5MB) containing an encoded video. See
              [our docs](/assets/inputs#videos) on video inputs for more information.

          duration: The duration in seconds. In reference mode, this is the output video length. In
              extend mode, this is the amount of footage added to the input video. Use "auto"
              to let the model choose a duration.

          mode: How the input video is used. `reference` generates a new video guided by the
              input, `extend` continues it, and `edit` transforms it according to the prompt.

          ratio: The resolution and aspect ratio of the output video.

          references: An optional array of image references to guide the output.

          resolution: The output resolution when editing or extending a video. In reference mode, use
              ratio instead.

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
        video_uri: str,
        duration: int | Omit = omit,
        ratio: Literal["1280:720", "720:1280", "960:960", "1464:628", "auto_720p", "940:940", "1460:624"] | Omit = omit,
        references: Iterable[video_to_video_create_params.Kling4FlashReference] | Omit = omit,
        reference_videos: Iterable[video_to_video_create_params.Kling4FlashReferenceVideo] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a video.

        Args:
          prompt_text: A text prompt describing what should happen in the video.

          video_uri: A HTTPS URL, Runway upload URI, or base64 data URI (e.g.
              `data:video/mp4;base64,...`, up to 5MB) containing an encoded video. See
              [our docs](/assets/inputs#videos) on video inputs for more information.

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
        prompt_video: str,
        duration: int | Omit = omit,
        ratio: Literal["adaptive", "21:9", "16:9", "4:3", "1:1", "3:4", "9:16"] | Omit = omit,
        reference_audio: Iterable[video_to_video_create_params.Hailuo3HighspeedReferenceAudio] | Omit = omit,
        references: Iterable[video_to_video_create_params.Hailuo3HighspeedReference] | Omit = omit,
        reference_videos: Iterable[video_to_video_create_params.Hailuo3HighspeedReferenceVideo] | Omit = omit,
        resolution: Literal["480p", "768p"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a video.

        Args:
          prompt_text: The text prompt describing the output video.

          prompt_video: A HTTPS URL, Runway upload URI, or base64 data URI (e.g.
              `data:video/mp4;base64,...`, up to 5MB) containing an encoded video. See
              [our docs](/assets/inputs#videos) on video inputs for more information.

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
        prompt_video: str,
        duration: int | Omit = omit,
        ratio: Literal["21:9", "16:9", "4:3", "1:1", "3:4", "9:16"] | Omit = omit,
        reference_audio: Iterable[video_to_video_create_params.Hailuo3LiteReferenceAudio] | Omit = omit,
        references: Iterable[video_to_video_create_params.Hailuo3LiteReference] | Omit = omit,
        reference_videos: Iterable[video_to_video_create_params.Hailuo3LiteReferenceVideo] | Omit = omit,
        resolution: Literal["480p", "768p"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a video.

        Args:
          prompt_text: The text prompt describing the output video.

          prompt_video: A HTTPS URL, Runway upload URI, or base64 data URI (e.g.
              `data:video/mp4;base64,...`, up to 5MB) containing an encoded video. See
              [our docs](/assets/inputs#videos) on video inputs for more information.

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
        prompt_video: str,
        audio: bool | Omit = omit,
        duration: Union[int, Literal["auto"]] | Omit = omit,
        mode: Literal["reference", "extend", "edit"] | Omit = omit,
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
        reference_audio: Iterable[video_to_video_create_params.Seedance2_5FlashReferenceAudio] | Omit = omit,
        references: Iterable[video_to_video_create_params.Seedance2_5FlashReference] | Omit = omit,
        reference_videos: Iterable[video_to_video_create_params.Seedance2_5FlashReferenceVideo] | Omit = omit,
        seed: int | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        """
        This endpoint will start a new task to generate a video from a video.

        Args:
          prompt_video: A HTTPS URL, Runway upload URI, or base64 data URI (e.g.
              `data:video/mp4;base64,...`, up to 5MB) containing an encoded video. See
              [our docs](/assets/inputs#videos) on video inputs for more information.

          audio: Whether to generate audio for the video.

          duration: Seconds of video to generate, or `auto` to let the model choose. `auto` is
              billed at the variant maximum up front; unused credits are refunded after the
              generation finishes. Defaults to 5.

          mode: How the input video is used. `reference` (the default) generates a new video
              conditioned on the input video and accepts `duration` and `ratio`. `extend`
              continues the input video, requires `promptText`, and matches the input aspect
              ratio, so `ratio` may not be provided. `edit` modifies the input video in place,
              requires `promptText`, requires `duration: "auto"`, and does not accept `ratio`.

          output_format: Container for the output video. `mov` keeps high colour precision for grading
              and compositing. Defaults to `mp4`.

          prompt_text: An optional text prompt up to 15000 characters describing what should appear in
              the output.

          ratio: The resolution of the output video. Seedance 2.5 Flash supports 480p and 720p.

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
        prompt_video: str,
        audio: bool | Omit = omit,
        duration: int | Omit = omit,
        mode: Literal["reference", "edit", "extend"] | Omit = omit,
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
        reference_audio: Iterable[video_to_video_create_params.HappywanReferenceAudio] | Omit = omit,
        references: Iterable[video_to_video_create_params.HappywanReference] | Omit = omit,
        reference_videos: Iterable[video_to_video_create_params.HappywanReferenceVideo] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> VideoToVideoCreateResponse:
        """
        This endpoint will start a new task to generate a video from a video.

        Args:
          prompt_text: A text prompt describing the output. Refer to inputs as Image 1, Video 1 or
              Audio 1, numbered in the order you add each type.

          prompt_video: A HTTPS URL, Runway upload URI, or base64 data URI (e.g.
              `data:video/mp4;base64,...`, up to 5MB) containing an encoded video. See
              [our docs](/assets/inputs#videos) on video inputs for more information.

          audio: Whether to generate audio with the video.

          duration: The number of seconds of duration for the output video. May not be provided when
              `mode` is `edit`.

          mode: How the input video is used. `reference` (the default) generates a new video
              with the input video as context, beside any other references. `edit` changes the
              input video in place: the output follows its length and framing, so `duration`
              may not be provided and `ratio` only picks the quality tier (`auto_480p`,
              `auto_720p` or `auto_1080p`). `extend` generates new footage before or after the
              input video, as the prompt says, for `duration` seconds; it follows the input's
              framing, so `ratio` only picks the quality tier, and it takes no other
              references.

          ratio: The resolution of the output video, as `<width>:<height>`, or `auto_480p`,
              `auto_720p` or `auto_1080p` to follow the framing of the inputs at that quality
              tier. When `mode` is `edit` or `extend`, only `auto_480p`, `auto_720p`, or
              `auto_1080p` may be provided.

          reference_audio: An optional array of audio references, each 2 to 45 seconds long. The combined
              duration across all audio references must not exceed 45 seconds. Not allowed
              when `mode` is `extend`.

          references: Images of characters, objects or styles to use in the video (up to 50). See
              [our docs](/assets/inputs#images) on image inputs for more information. Not
              allowed when `mode` is `extend`.

          reference_videos: An optional array of video references, each 2 to 45 seconds long. The combined
              duration across all video references must not exceed 45 seconds. See
              [our docs](/assets/inputs#videos) on video inputs for more information. Only
              allowed when `mode` is `reference`.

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
        prompt_video: str,
        audio: bool | Omit = omit,
        duration: int | Omit = omit,
        mode: Literal["reference", "edit", "extend"] | Omit = omit,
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
        reference_audio: Iterable[video_to_video_create_params.HappywanPrimeReferenceAudio] | Omit = omit,
        references: Iterable[video_to_video_create_params.HappywanPrimeReference] | Omit = omit,
        reference_videos: Iterable[video_to_video_create_params.HappywanPrimeReferenceVideo] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> VideoToVideoCreateResponse:
        """
        This endpoint will start a new task to generate a video from a video.

        Args:
          prompt_text: A text prompt describing the output. Refer to inputs as Image 1, Video 1 or
              Audio 1, numbered in the order you add each type.

          prompt_video: A HTTPS URL, Runway upload URI, or base64 data URI (e.g.
              `data:video/mp4;base64,...`, up to 5MB) containing an encoded video. See
              [our docs](/assets/inputs#videos) on video inputs for more information.

          audio: Whether to generate audio with the video.

          duration: The number of seconds of duration for the output video. May not be provided when
              `mode` is `edit`.

          mode: How the input video is used. `reference` (the default) generates a new video
              with the input video as context, beside any other references. `edit` changes the
              input video in place: the output follows its length and framing, so `duration`
              may not be provided and `ratio` only picks the quality tier (`auto_480p`,
              `auto_720p` or `auto_1080p`). `extend` generates new footage before or after the
              input video, as the prompt says, for `duration` seconds; it follows the input's
              framing, so `ratio` only picks the quality tier, and it takes no other
              references.

          ratio: The resolution of the output video, as `<width>:<height>`, or `auto_480p`,
              `auto_720p` or `auto_1080p` to follow the framing of the inputs at that quality
              tier. When `mode` is `edit` or `extend`, only `auto_480p`, `auto_720p`, or
              `auto_1080p` may be provided.

          reference_audio: An optional array of audio references, each 2 to 45 seconds long. The combined
              duration across all audio references must not exceed 45 seconds. Not allowed
              when `mode` is `extend`.

          references: Images of characters, objects or styles to use in the video (up to 50). See
              [our docs](/assets/inputs#images) on image inputs for more information. Not
              allowed when `mode` is `extend`.

          reference_videos: An optional array of video references, each 2 to 45 seconds long. The combined
              duration across all video references must not exceed 45 seconds. See
              [our docs](/assets/inputs#videos) on video inputs for more information. Only
              allowed when `mode` is `reference`.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        ...

    @required_args(
        ["model", "video_uri"],
        ["model", "prompt_text", "prompt_video"],
        ["model", "prompt_video"],
        ["model", "prompt_text", "video_uri"],
    )
    async def create(
        self,
        *,
        model: Literal["aleph2"]
        | Literal["klingO3_4k"]
        | Literal["hailuo3"]
        | Literal["klingO3_pro"]
        | Literal["klingO3_standard"]
        | Literal["seedance2"]
        | Literal["seedance2_fast"]
        | Literal["seedance2_mini"]
        | Literal["gemini_omni_flash"]
        | Literal["gemini_omni_flash_1.1"]
        | Literal["seedance2_5"]
        | Literal["kling_4"]
        | Literal["gemini_omni_flash_1.2"]
        | Literal["kling_4_flash"]
        | Literal["hailuo3_highspeed"]
        | Literal["hailuo3_lite"]
        | Literal["seedance2_5_flash"]
        | Literal["happywan"]
        | Literal["happywan_prime"],
        video_uri: str | Omit = omit,
        content_moderation: video_to_video_create_params.Variant0ContentModeration | Omit = omit,
        keyframes: Iterable[video_to_video_create_params.Variant0Keyframe] | Omit = omit,
        output_format: Literal["mp4", "prores", "png_sequence", "sdr_rec709_10bit"]
        | Literal["mp4", "mov"]
        | Omit = omit,
        prompt_text: str | Omit = omit,
        prores_profile: Literal["422", "4444", "422 Proxy", "422 LT", "422 HQ", "4444 XQ"] | Omit = omit,
        ratio: str
        | Literal["adaptive", "21:9", "16:9", "4:3", "1:1", "3:4", "9:16"]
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
        seed: int | Omit = omit,
        target_aspect_ratio: Literal["16:9", "4:3", "3:2", "1:1", "2:3", "3:4", "9:16", "21:9"] | Omit = omit,
        prompt_video: str | Omit = omit,
        provider_settings: video_to_video_create_params.KlingO3_4kProviderSettings
        | video_to_video_create_params.KlingO3ProProviderSettings
        | video_to_video_create_params.KlingO3StandardProviderSettings
        | Omit = omit,
        references: Union[str, Iterable[video_to_video_create_params.KlingO3_4kReferencesPromptImage]]
        | Iterable[video_to_video_create_params.Hailuo3Reference]
        | Union[str, Iterable[video_to_video_create_params.KlingO3ProReferencesPromptImage]]
        | Union[str, Iterable[video_to_video_create_params.KlingO3StandardReferencesPromptImage]]
        | Iterable[video_to_video_create_params.Seedance2Reference]
        | Iterable[video_to_video_create_params.Seedance2FastReference]
        | Iterable[video_to_video_create_params.Seedance2MiniReference]
        | Iterable[video_to_video_create_params.GeminiOmniFlashReference]
        | Iterable[video_to_video_create_params.GeminiOmniFlash1_1Reference]
        | Iterable[video_to_video_create_params.Seedance2_5Reference]
        | Iterable[video_to_video_create_params.Kling4Reference]
        | Iterable[video_to_video_create_params.GeminiOmniFlash1_2Reference]
        | Iterable[video_to_video_create_params.Kling4FlashReference]
        | Iterable[video_to_video_create_params.Hailuo3HighspeedReference]
        | Iterable[video_to_video_create_params.Hailuo3LiteReference]
        | Iterable[video_to_video_create_params.Seedance2_5FlashReference]
        | Iterable[video_to_video_create_params.HappywanReference]
        | Iterable[video_to_video_create_params.HappywanPrimeReference]
        | Omit = omit,
        duration: int | Union[int, Literal["auto"]] | Union[Literal["auto"], int] | Omit = omit,
        reference_audio: Iterable[video_to_video_create_params.Hailuo3ReferenceAudio]
        | Iterable[video_to_video_create_params.Seedance2ReferenceAudio]
        | Iterable[video_to_video_create_params.Seedance2FastReferenceAudio]
        | Iterable[video_to_video_create_params.Seedance2MiniReferenceAudio]
        | Iterable[video_to_video_create_params.Seedance2_5ReferenceAudio]
        | Iterable[video_to_video_create_params.Hailuo3HighspeedReferenceAudio]
        | Iterable[video_to_video_create_params.Hailuo3LiteReferenceAudio]
        | Iterable[video_to_video_create_params.Seedance2_5FlashReferenceAudio]
        | Iterable[video_to_video_create_params.HappywanReferenceAudio]
        | Iterable[video_to_video_create_params.HappywanPrimeReferenceAudio]
        | Omit = omit,
        reference_videos: Iterable[video_to_video_create_params.Hailuo3ReferenceVideo]
        | Iterable[video_to_video_create_params.Seedance2ReferenceVideo]
        | Iterable[video_to_video_create_params.Seedance2FastReferenceVideo]
        | Iterable[video_to_video_create_params.Seedance2MiniReferenceVideo]
        | Iterable[video_to_video_create_params.Seedance2_5ReferenceVideo]
        | Iterable[object]
        | Iterable[video_to_video_create_params.Kling4FlashReferenceVideo]
        | Iterable[video_to_video_create_params.Hailuo3HighspeedReferenceVideo]
        | Iterable[video_to_video_create_params.Hailuo3LiteReferenceVideo]
        | Iterable[video_to_video_create_params.Seedance2_5FlashReferenceVideo]
        | Iterable[video_to_video_create_params.HappywanReferenceVideo]
        | Iterable[video_to_video_create_params.HappywanPrimeReferenceVideo]
        | Omit = omit,
        resolution: Literal["768p", "2k", "768P", "2K"]
        | Literal["360p", "720p", "1080p", "4k"]
        | Literal["480p", "768p"]
        | Omit = omit,
        audio: bool | Omit = omit,
        bitrate: Literal["standard", "high"] | Omit = omit,
        mode: Literal["reference", "extend", "edit"] | Literal["reference", "edit", "extend"] | Omit = omit,
        draft: bool | Omit = omit,
        hdr: bool | Omit = omit,
        prompt_image: Union[str, Iterable[object]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncNewTaskCreatedResponse:
        return await self._post(
            "/v1/video_to_video",
            body=await async_maybe_transform(
                {
                    "model": model,
                    "video_uri": video_uri,
                    "content_moderation": content_moderation,
                    "keyframes": keyframes,
                    "output_format": output_format,
                    "prompt_text": prompt_text,
                    "prores_profile": prores_profile,
                    "ratio": ratio,
                    "seed": seed,
                    "target_aspect_ratio": target_aspect_ratio,
                    "prompt_video": prompt_video,
                    "provider_settings": provider_settings,
                    "references": references,
                    "duration": duration,
                    "reference_audio": reference_audio,
                    "reference_videos": reference_videos,
                    "resolution": resolution,
                    "audio": audio,
                    "bitrate": bitrate,
                    "mode": mode,
                    "draft": draft,
                    "hdr": hdr,
                    "prompt_image": prompt_image,
                },
                video_to_video_create_params.VideoToVideoCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=create_async_waitable_resource(VideoToVideoCreateResponse, self._client),
        )


class VideoToVideoResourceWithRawResponse:
    def __init__(self, video_to_video: VideoToVideoResource) -> None:
        self._video_to_video = video_to_video

        self.create = to_raw_response_wrapper(
            video_to_video.create,
        )


class AsyncVideoToVideoResourceWithRawResponse:
    def __init__(self, video_to_video: AsyncVideoToVideoResource) -> None:
        self._video_to_video = video_to_video

        self.create = async_to_raw_response_wrapper(
            video_to_video.create,
        )


class VideoToVideoResourceWithStreamingResponse:
    def __init__(self, video_to_video: VideoToVideoResource) -> None:
        self._video_to_video = video_to_video

        self.create = to_streamed_response_wrapper(
            video_to_video.create,
        )


class AsyncVideoToVideoResourceWithStreamingResponse:
    def __init__(self, video_to_video: AsyncVideoToVideoResource) -> None:
        self._video_to_video = video_to_video

        self.create = async_to_streamed_response_wrapper(
            video_to_video.create,
        )
