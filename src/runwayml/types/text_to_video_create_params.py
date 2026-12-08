# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union, Iterable
from typing_extensions import Literal, Required, Annotated, TypeAlias, TypedDict

from .._utils import PropertyInfo

__all__ = [
    "TextToVideoCreateParams",
    "Gen4_5",
    "Gen4_5ContentModeration",
    "Veo3_1",
    "Veo3_1Fast",
    "KlingO3_4k",
    "KlingO3_4kProviderSettings",
    "KlingO3_4kProviderSettingsMultiPrompt",
    "Hailuo3",
    "Hailuo3ReferenceAudio",
    "Hailuo3Reference",
    "Hailuo3ReferenceVideo",
    "Kling3_0_4k",
    "Kling3_0_4kProviderSettings",
    "Kling3_0_4kProviderSettingsMultiPrompt",
    "Happyhorse1_0",
    "Kling2_5TurboPro",
    "Kling3_0Pro",
    "Kling3_0ProProviderSettings",
    "Kling3_0ProProviderSettingsMultiPrompt",
    "Kling3_0Standard",
    "Kling3_0StandardProviderSettings",
    "Kling3_0StandardProviderSettingsMultiPrompt",
    "KlingO3Pro",
    "KlingO3ProProviderSettings",
    "KlingO3ProProviderSettingsMultiPrompt",
    "KlingO3Standard",
    "KlingO3StandardProviderSettings",
    "KlingO3StandardProviderSettingsMultiPrompt",
    "Seedance2",
    "Seedance2ReferenceAudio",
    "Seedance2Reference",
    "Seedance2ReferenceVideo",
    "Seedance2Fast",
    "Seedance2FastReferenceAudio",
    "Seedance2FastReference",
    "Seedance2FastReferenceVideo",
    "Seedance2Mini",
    "Seedance2MiniReferenceAudio",
    "Seedance2MiniReference",
    "Seedance2MiniReferenceVideo",
    "GeminiOmniFlash",
    "GrokImagine1_5",
    "GrokImagine1_5ReferenceAudio",
    "GrokImagine1_5Reference",
    "Wan3",
    "Wan3ReferenceAudio",
    "Wan3Reference",
    "Wan3ReferenceVideo",
    "GeminiOmniFlash1_1",
    "GeminiOmniFlash1_1Reference",
    "GeminiOmniFlash1_1ReferenceVideo",
    "Wan3Prime",
    "Wan3PrimeReferenceAudio",
    "Wan3PrimeReference",
    "Wan3PrimeReferenceVideo",
    "H3Max",
    "Seedance2_5",
    "Seedance2_5ReferenceAudio",
    "Seedance2_5Reference",
    "Seedance2_5ReferenceVideo",
    "GrokImagine1_5Lite",
    "Kling4",
    "Kling4Reference",
    "GeminiOmniFlash1_2",
    "GeminiOmniFlash1_2Reference",
    "GeminiOmniFlash1_2ReferenceVideo",
    "Kling4Flash",
    "Kling4FlashReference",
    "Kling4FlashReferenceVideo",
    "Hailuo3Highspeed",
    "Hailuo3HighspeedReferenceAudio",
    "Hailuo3HighspeedReference",
    "Hailuo3HighspeedReferenceVideo",
    "Hailuo3Lite",
    "Hailuo3LiteReferenceAudio",
    "Hailuo3LiteReference",
    "Hailuo3LiteReferenceVideo",
    "Seedance2_5Flash",
    "Seedance2_5FlashReferenceAudio",
    "Seedance2_5FlashReference",
    "Seedance2_5FlashReferenceVideo",
    "Happywan",
    "HappywanReferenceAudio",
    "HappywanReference",
    "HappywanReferenceVideo",
    "HappywanPrime",
    "HappywanPrimeReferenceAudio",
    "HappywanPrimeReference",
    "HappywanPrimeReferenceVideo",
]


class Gen4_5(TypedDict, total=False):
    duration: Required[int]
    """The number of seconds of duration for the output video.

    Must be an integer from 2 to 10.
    """

    model: Required[Literal["gen4.5"]]

    prompt_text: Required[Annotated[str, PropertyInfo(alias="promptText")]]
    """A non-empty string up to 1000 characters (measured in UTF-16 code units).

    This should describe in detail what should appear in the output.
    """

    ratio: Required[Literal["1280:720", "720:1280"]]
    """The resolution of the output video."""

    content_moderation: Annotated[Gen4_5ContentModeration, PropertyInfo(alias="contentModeration")]
    """Settings that affect the behavior of the content moderation system."""

    output_format: Annotated[
        Literal[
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
        ],
        PropertyInfo(alias="outputFormat"),
    ]
    """The container/encoding of the output.

    `mp4` (default) returns an H.264 .mp4. `prores` returns a ProRes .mov.
    `png_sequence` returns a .zip of PNG frames (plus a separate .wav artifact when
    the output has audio). `hdr10` (HEVC Main 10, BT.2020 + PQ) and `hlg` (HEVC Main
    10, BT.2020 + HLG) return true-HDR 10-bit .mp4s; `sdr_rec709_10bit` returns a
    10-bit Rec.709 HEVC .mp4 for SDR grading pipelines; `hdr_pq_12bit_master`
    returns a 12-bit 4:4:4 BT.2020 + PQ HEVC .mov with measured HDR10 content-light
    metadata for mastering; `hdr_prores` returns a BT.2020 + PQ ProRes .mov
    editorial mezzanine, whose tier is selectable with `proresProfile` (`422`,
    `422 HQ`, or `4444`; defaults to `422 HQ`); `hdr_png_sequence` returns a .zip of
    16-bit PNG frames carrying the PQ signal losslessly (plus a colorimetry.json
    sidecar and a separate .wav when the output has audio); `hdr_exr_sequence`
    returns a .zip of half-float OpenEXR frames carrying the HDR signal as linear
    BT.2020 display light, 1.0 = 100 nits (plus a colorimetry.json sidecar and a
    separate .wav when the output has audio); `hdr_exr_acescg_sequence_1_3` returns
    the same delivery as scene-referred ACEScg (inverted through the ACES 1.3 Output
    Transform), reading correctly with the stock `ACES - ACEScg` input transform in
    ACES-configured pipelines, with VFX sequence frame naming (frame.0001.exr).
    Non-mp4 formats incur an additional per-second credit surcharge: 5 credits per
    second for `prores` and `png_sequence`, and 20 credits per second for every
    10-bit and deeper profile (including the 12-bit, 16-bit, and EXR ones), rising
    to 40 credits per second when the output is larger than 4 megapixels — that
    includes 1440p (2560x1440 is under the line, but anything larger crosses it) up
    through 4K.
    """

    prores_profile: Annotated[
        Literal["422", "4444", "422 Proxy", "422 LT", "422 HQ", "4444 XQ"], PropertyInfo(alias="proresProfile")
    ]
    """The ProRes profile to use.

    Only valid when `outputFormat` is `prores` or `hdr_prores`. For `prores`, any
    profile is accepted and the default is `4444`. For `hdr_prores`, only `422`,
    `422 HQ` and `4444` are available and the default is `422 HQ` — `422 Proxy` and
    `422 LT` quantize too heavily to hold the HDR gradients, and 12-bit output is
    served by `hdr_pq_12bit_master` instead of `4444 XQ`.
    """

    seed: int
    """If unspecified, a random number is chosen.

    Varying the seed integer is a way to get different results for the same other
    request parameters. Using the same seed integer for an identical request will
    produce similar results.
    """


class Gen4_5ContentModeration(TypedDict, total=False):
    """Settings that affect the behavior of the content moderation system."""

    public_figure_threshold: Annotated[Literal["auto", "low"], PropertyInfo(alias="publicFigureThreshold")]
    """
    When set to `low`, the content moderation system will be less strict about
    preventing generations that include recognizable public figures.
    """


class Veo3_1(TypedDict, total=False):
    model: Required[Literal["veo3.1"]]

    prompt_text: Required[Annotated[str, PropertyInfo(alias="promptText")]]
    """A non-empty string up to 1000 characters (measured in UTF-16 code units).

    This should describe in detail what should appear in the output.
    """

    ratio: Required[Literal["1280:720", "720:1280", "1080:1920", "1920:1080"]]
    """The resolution of the output video."""

    audio: bool
    """Whether to generate audio for the video. Audio inclusion affects pricing."""

    duration: Literal[4, 6, 8]
    """The number of seconds of duration for the output video."""

    negative_prompt: Annotated[str, PropertyInfo(alias="negativePrompt")]
    """Text describing what should not appear in the output video."""

    seed: int
    """If unspecified, a random number is chosen.

    Varying the seed integer is a way to get different results for the same other
    request parameters. Using the same seed integer for an identical request will
    produce similar results.
    """


class Veo3_1Fast(TypedDict, total=False):
    model: Required[Literal["veo3.1_fast"]]

    prompt_text: Required[Annotated[str, PropertyInfo(alias="promptText")]]
    """A non-empty string up to 1000 characters (measured in UTF-16 code units).

    This should describe in detail what should appear in the output.
    """

    ratio: Required[Literal["1280:720", "720:1280", "1080:1920", "1920:1080"]]
    """The resolution of the output video."""

    audio: bool
    """Whether to generate audio for the video. Audio inclusion affects pricing."""

    duration: Literal[4, 6, 8]
    """The number of seconds of duration for the output video."""

    negative_prompt: Annotated[str, PropertyInfo(alias="negativePrompt")]
    """Text describing what should not appear in the output video."""

    seed: int
    """If unspecified, a random number is chosen.

    Varying the seed integer is a way to get different results for the same other
    request parameters. Using the same seed integer for an identical request will
    produce similar results.
    """


class KlingO3_4k(TypedDict, total=False):
    model: Required[Literal["klingO3_4k"]]

    ratio: Required[Literal["3840:2160", "2160:3840", "2880:2880"]]
    """The resolution of the output video."""

    audio: bool
    """Whether to generate audio for the video."""

    duration: int
    """The number of seconds of duration for the output video."""

    prompt_text: Annotated[str, PropertyInfo(alias="promptText")]
    """A text prompt describing what should appear in the output video."""

    provider_settings: Annotated[KlingO3_4kProviderSettings, PropertyInfo(alias="providerSettings")]
    """Provider-specific settings for multishot video generation."""


class KlingO3_4kProviderSettingsMultiPrompt(TypedDict, total=False):
    duration: Required[int]
    """Duration in seconds for this segment."""

    prompt: Required[str]
    """The text prompt for this segment."""


class KlingO3_4kProviderSettings(TypedDict, total=False):
    """Provider-specific settings for multishot video generation."""

    multi_prompt: Annotated[Iterable[KlingO3_4kProviderSettingsMultiPrompt], PropertyInfo(alias="multiPrompt")]
    """An array of prompt segments for multishot video generation.

    Each segment has its own prompt and duration. Total duration across all segments
    must be between 3 and 15 seconds. `promptText` is still required when `shotType`
    is `"intelligence"`.
    """

    shot_type: Annotated[Literal["intelligence", "customize"], PropertyInfo(alias="shotType")]
    """Shot transition type for multishot videos.

    Defaults to "customize" when multiPrompt is provided.
    """


class Hailuo3(TypedDict, total=False):
    model: Required[Literal["hailuo3"]]

    prompt_text: Required[Annotated[str, PropertyInfo(alias="promptText")]]
    """A non-empty text prompt describing what should appear in the output."""

    duration: int
    """The number of seconds of duration for the output video."""

    ratio: Literal["adaptive", "21:9", "16:9", "4:3", "1:1", "3:4", "9:16"]
    """The aspect ratio of the output video.

    Use adaptive only when image or video references are provided; text-only
    requests require a concrete ratio.
    """

    reference_audio: Annotated[Iterable[Hailuo3ReferenceAudio], PropertyInfo(alias="referenceAudio")]
    """An optional array of audio references.

    Audio references require a text prompt, and the total combined duration must not
    exceed 15 seconds.
    """

    references: Iterable[Hailuo3Reference]
    """An optional array of image references (up to 9).

    See [our docs](/assets/inputs#images) on image inputs for more information.
    """

    reference_videos: Annotated[Iterable[Hailuo3ReferenceVideo], PropertyInfo(alias="referenceVideos")]
    """An optional array of video references.

    The combined duration across all video references must not exceed 15 seconds.
    See [our docs](/assets/inputs#videos) on video inputs for more information.
    """

    resolution: Literal["768p", "2k", "768P", "2K"]
    """The output resolution. Hailuo 3.0 supports 768p and 2k.

    - `768P` - Deprecated: Use "768p" instead.
    - `2K` - Deprecated: Use "2k" instead.
    """


class Hailuo3ReferenceAudio(TypedDict, total=False):
    """
    An audio reference allows the model to use the audio as additional context for the output.
    """

    type: Required[Literal["audio"]]

    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:audio/mp3;base64,...`, up to 5MB) containing an encoded audio. See
    [our docs](/assets/inputs#audio) on audio inputs for more information.
    """


class Hailuo3Reference(TypedDict, total=False):
    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:image/png;base64,...`, up to 5MB) containing an encoded image. See
    [our docs](/assets/inputs#images) on image inputs for more information.
    """


class Hailuo3ReferenceVideo(TypedDict, total=False):
    """
    A video reference allows the model to use the video as additional context for the output.
    """

    type: Required[Literal["video"]]

    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:video/mp4;base64,...`, up to 5MB) containing an encoded video. See
    [our docs](/assets/inputs#videos) on video inputs for more information.
    """


class Kling3_0_4k(TypedDict, total=False):
    model: Required[Literal["kling3.0_4k"]]

    ratio: Required[Literal["3840:2160", "2160:3840", "2880:2880"]]
    """The resolution of the output video."""

    audio: bool
    """Whether to generate audio for the video."""

    cfg_scale: Annotated[float, PropertyInfo(alias="cfgScale")]
    """Creativity/freedom scale for generation.

    0 gives the model maximum creative freedom, 1 makes it follow the prompt most
    strictly. Defaults to 0.5.
    """

    duration: int
    """The number of seconds of duration for the output video."""

    prompt_text: Annotated[str, PropertyInfo(alias="promptText")]
    """A text prompt describing what should appear in the output video."""

    provider_settings: Annotated[Kling3_0_4kProviderSettings, PropertyInfo(alias="providerSettings")]
    """Provider-specific settings for multishot video generation."""


class Kling3_0_4kProviderSettingsMultiPrompt(TypedDict, total=False):
    duration: Required[int]
    """Duration in seconds for this segment."""

    prompt: Required[str]
    """The text prompt for this segment."""


class Kling3_0_4kProviderSettings(TypedDict, total=False):
    """Provider-specific settings for multishot video generation."""

    multi_prompt: Annotated[Iterable[Kling3_0_4kProviderSettingsMultiPrompt], PropertyInfo(alias="multiPrompt")]
    """An array of prompt segments for multishot video generation.

    Each segment has its own prompt and duration. Total duration across all segments
    must be between 3 and 15 seconds. `promptText` is still required when `shotType`
    is `"intelligence"`.
    """

    shot_type: Annotated[Literal["intelligence", "customize"], PropertyInfo(alias="shotType")]
    """Shot transition type for multishot videos.

    Defaults to "customize" when multiPrompt is provided.
    """


class Happyhorse1_0(TypedDict, total=False):
    model: Required[Literal["happyhorse_1_0"]]

    prompt_text: Required[Annotated[str, PropertyInfo(alias="promptText")]]
    """A non-empty string up to 2500 characters (measured in UTF-16 code units).

    This should describe in detail what should appear in the output.
    """

    duration: int
    """The number of seconds of duration for the output video."""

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
    """The resolution of the output video."""


class Kling2_5TurboPro(TypedDict, total=False):
    model: Required[Literal["kling2.5_turbo_pro"]]

    prompt_text: Required[Annotated[str, PropertyInfo(alias="promptText")]]
    """A text prompt describing what should appear in the output video."""

    cfg_scale: Annotated[float, PropertyInfo(alias="cfgScale")]
    """Creativity/freedom scale for generation.

    0 gives the model maximum creative freedom, 1 makes it follow the prompt most
    strictly. Defaults to 0.5.
    """

    duration: Literal[5, 10]
    """The duration of the output video in seconds. Defaults to 5."""

    ratio: Literal["1920:1080", "1440:1440", "1080:1920", "1280:720", "720:720", "720:1280"]


class Kling3_0Pro(TypedDict, total=False):
    model: Required[Literal["kling3.0_pro"]]

    ratio: Required[Literal["1920:1080", "1080:1920", "1440:1440"]]
    """The resolution of the output video."""

    audio: bool
    """Whether to generate audio for the video."""

    cfg_scale: Annotated[float, PropertyInfo(alias="cfgScale")]
    """Creativity/freedom scale for generation.

    0 gives the model maximum creative freedom, 1 makes it follow the prompt most
    strictly. Defaults to 0.5.
    """

    duration: int
    """The number of seconds of duration for the output video."""

    prompt_text: Annotated[str, PropertyInfo(alias="promptText")]
    """A text prompt describing what should appear in the output video."""

    provider_settings: Annotated[Kling3_0ProProviderSettings, PropertyInfo(alias="providerSettings")]
    """Provider-specific settings for multishot video generation."""


class Kling3_0ProProviderSettingsMultiPrompt(TypedDict, total=False):
    duration: Required[int]
    """Duration in seconds for this segment."""

    prompt: Required[str]
    """The text prompt for this segment."""


class Kling3_0ProProviderSettings(TypedDict, total=False):
    """Provider-specific settings for multishot video generation."""

    multi_prompt: Annotated[Iterable[Kling3_0ProProviderSettingsMultiPrompt], PropertyInfo(alias="multiPrompt")]
    """An array of prompt segments for multishot video generation.

    Each segment has its own prompt and duration. Total duration across all segments
    must be between 3 and 15 seconds. `promptText` is still required when `shotType`
    is `"intelligence"`.
    """

    shot_type: Annotated[Literal["intelligence", "customize"], PropertyInfo(alias="shotType")]
    """Shot transition type for multishot videos.

    Defaults to "customize" when multiPrompt is provided.
    """


class Kling3_0Standard(TypedDict, total=False):
    model: Required[Literal["kling3.0_standard"]]

    ratio: Required[Literal["1280:720", "720:1280", "960:960"]]
    """The resolution of the output video."""

    audio: bool
    """Whether to generate audio for the video."""

    cfg_scale: Annotated[float, PropertyInfo(alias="cfgScale")]
    """Creativity/freedom scale for generation.

    0 gives the model maximum creative freedom, 1 makes it follow the prompt most
    strictly. Defaults to 0.5.
    """

    duration: int
    """The number of seconds of duration for the output video."""

    prompt_text: Annotated[str, PropertyInfo(alias="promptText")]
    """A text prompt describing what should appear in the output video."""

    provider_settings: Annotated[Kling3_0StandardProviderSettings, PropertyInfo(alias="providerSettings")]
    """Provider-specific settings for multishot video generation."""


class Kling3_0StandardProviderSettingsMultiPrompt(TypedDict, total=False):
    duration: Required[int]
    """Duration in seconds for this segment."""

    prompt: Required[str]
    """The text prompt for this segment."""


class Kling3_0StandardProviderSettings(TypedDict, total=False):
    """Provider-specific settings for multishot video generation."""

    multi_prompt: Annotated[Iterable[Kling3_0StandardProviderSettingsMultiPrompt], PropertyInfo(alias="multiPrompt")]
    """An array of prompt segments for multishot video generation.

    Each segment has its own prompt and duration. Total duration across all segments
    must be between 3 and 15 seconds. `promptText` is still required when `shotType`
    is `"intelligence"`.
    """

    shot_type: Annotated[Literal["intelligence", "customize"], PropertyInfo(alias="shotType")]
    """Shot transition type for multishot videos.

    Defaults to "customize" when multiPrompt is provided.
    """


class KlingO3Pro(TypedDict, total=False):
    model: Required[Literal["klingO3_pro"]]

    ratio: Required[Literal["1920:1080", "1080:1920", "1440:1440"]]
    """The resolution of the output video."""

    audio: bool
    """Whether to generate audio for the video."""

    duration: int
    """The number of seconds of duration for the output video."""

    prompt_text: Annotated[str, PropertyInfo(alias="promptText")]
    """A text prompt describing what should appear in the output video."""

    provider_settings: Annotated[KlingO3ProProviderSettings, PropertyInfo(alias="providerSettings")]
    """Provider-specific settings for multishot video generation."""


class KlingO3ProProviderSettingsMultiPrompt(TypedDict, total=False):
    duration: Required[int]
    """Duration in seconds for this segment."""

    prompt: Required[str]
    """The text prompt for this segment."""


class KlingO3ProProviderSettings(TypedDict, total=False):
    """Provider-specific settings for multishot video generation."""

    multi_prompt: Annotated[Iterable[KlingO3ProProviderSettingsMultiPrompt], PropertyInfo(alias="multiPrompt")]
    """An array of prompt segments for multishot video generation.

    Each segment has its own prompt and duration. Total duration across all segments
    must be between 3 and 15 seconds. `promptText` is still required when `shotType`
    is `"intelligence"`.
    """

    shot_type: Annotated[Literal["intelligence", "customize"], PropertyInfo(alias="shotType")]
    """Shot transition type for multishot videos.

    Defaults to "customize" when multiPrompt is provided.
    """


class KlingO3Standard(TypedDict, total=False):
    model: Required[Literal["klingO3_standard"]]

    ratio: Required[Literal["1280:720", "720:1280", "960:960"]]
    """The resolution of the output video."""

    audio: bool
    """Whether to generate audio for the video."""

    duration: int
    """The number of seconds of duration for the output video."""

    prompt_text: Annotated[str, PropertyInfo(alias="promptText")]
    """A text prompt describing what should appear in the output video."""

    provider_settings: Annotated[KlingO3StandardProviderSettings, PropertyInfo(alias="providerSettings")]
    """Provider-specific settings for multishot video generation."""


class KlingO3StandardProviderSettingsMultiPrompt(TypedDict, total=False):
    duration: Required[int]
    """Duration in seconds for this segment."""

    prompt: Required[str]
    """The text prompt for this segment."""


class KlingO3StandardProviderSettings(TypedDict, total=False):
    """Provider-specific settings for multishot video generation."""

    multi_prompt: Annotated[Iterable[KlingO3StandardProviderSettingsMultiPrompt], PropertyInfo(alias="multiPrompt")]
    """An array of prompt segments for multishot video generation.

    Each segment has its own prompt and duration. Total duration across all segments
    must be between 3 and 15 seconds. `promptText` is still required when `shotType`
    is `"intelligence"`.
    """

    shot_type: Annotated[Literal["intelligence", "customize"], PropertyInfo(alias="shotType")]
    """Shot transition type for multishot videos.

    Defaults to "customize" when multiPrompt is provided.
    """


class Seedance2(TypedDict, total=False):
    model: Required[Literal["seedance2"]]

    prompt_text: Required[Annotated[str, PropertyInfo(alias="promptText")]]
    """
    A non-empty text prompt up to 10000 characters describing what should appear in
    the output.
    """

    audio: bool
    """Whether to generate audio for the video."""

    bitrate: Literal["standard", "high"]
    """Bitrate of the output video.

    `high` keeps more detail with fewer compression artifacts, at a larger file
    size. Defaults to `standard`.
    """

    duration: Union[int, Literal["auto"]]
    """Seconds of video to generate, or `auto` to let the model choose.

    `auto` is billed at the variant maximum up front; unused credits are refunded
    after the generation finishes.
    """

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
    """The resolution of the output video."""

    reference_audio: Annotated[Iterable[Seedance2ReferenceAudio], PropertyInfo(alias="referenceAudio")]
    """An optional array of audio references.

    The total combined duration must not exceed 15 seconds.
    """

    references: Iterable[Seedance2Reference]
    """An optional array of image references (up to 9).

    See [our docs](/assets/inputs#images) on image inputs for more information.
    """

    reference_videos: Annotated[Iterable[Seedance2ReferenceVideo], PropertyInfo(alias="referenceVideos")]
    """An optional array of video references.

    The combined duration across all video references must not exceed 15 seconds.
    See [our docs](/assets/inputs#videos) on video inputs for more information.
    """

    seed: int
    """If unspecified, a random number is chosen.

    Varying the seed integer is a way to get different results for the same other
    request parameters. Using the same seed integer for an identical request will
    produce similar results.
    """


class Seedance2ReferenceAudio(TypedDict, total=False):
    """
    An audio reference allows the model to use the audio as additional context for the output.
    """

    type: Required[Literal["audio"]]

    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:audio/mp3;base64,...`, up to 5MB) containing an encoded audio. See
    [our docs](/assets/inputs#audio) on audio inputs for more information.
    """


class Seedance2Reference(TypedDict, total=False):
    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:image/png;base64,...`, up to 5MB) containing an encoded image. See
    [our docs](/assets/inputs#images) on image inputs for more information.
    """


class Seedance2ReferenceVideo(TypedDict, total=False):
    """
    A video reference allows the model to use the video as additional context for the output.
    """

    type: Required[Literal["video"]]

    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:video/mp4;base64,...`, up to 5MB) containing an encoded video. See
    [our docs](/assets/inputs#videos) on video inputs for more information.
    """


class Seedance2Fast(TypedDict, total=False):
    model: Required[Literal["seedance2_fast"]]

    prompt_text: Required[Annotated[str, PropertyInfo(alias="promptText")]]
    """
    A non-empty text prompt up to 10000 characters describing what should appear in
    the output.
    """

    audio: bool
    """Whether to generate audio for the video."""

    bitrate: Literal["standard", "high"]
    """Bitrate of the output video.

    `high` keeps more detail with fewer compression artifacts, at a larger file
    size. Defaults to `standard`.
    """

    duration: Union[int, Literal["auto"]]
    """Seconds of video to generate, or `auto` to let the model choose.

    `auto` is billed at the variant maximum up front; unused credits are refunded
    after the generation finishes.
    """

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
    """The resolution of the output video.

    Seedance 2.0 Fast supports 480p and 720p only.
    """

    reference_audio: Annotated[Iterable[Seedance2FastReferenceAudio], PropertyInfo(alias="referenceAudio")]
    """An optional array of audio references.

    The total combined duration must not exceed 15 seconds.
    """

    references: Iterable[Seedance2FastReference]
    """An optional array of image references (up to 9).

    See [our docs](/assets/inputs#images) on image inputs for more information.
    """

    reference_videos: Annotated[Iterable[Seedance2FastReferenceVideo], PropertyInfo(alias="referenceVideos")]
    """An optional array of video references.

    The combined duration across all video references must not exceed 15 seconds.
    See [our docs](/assets/inputs#videos) on video inputs for more information.
    """

    seed: int
    """If unspecified, a random number is chosen.

    Varying the seed integer is a way to get different results for the same other
    request parameters. Using the same seed integer for an identical request will
    produce similar results.
    """


class Seedance2FastReferenceAudio(TypedDict, total=False):
    """
    An audio reference allows the model to use the audio as additional context for the output.
    """

    type: Required[Literal["audio"]]

    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:audio/mp3;base64,...`, up to 5MB) containing an encoded audio. See
    [our docs](/assets/inputs#audio) on audio inputs for more information.
    """


class Seedance2FastReference(TypedDict, total=False):
    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:image/png;base64,...`, up to 5MB) containing an encoded image. See
    [our docs](/assets/inputs#images) on image inputs for more information.
    """


class Seedance2FastReferenceVideo(TypedDict, total=False):
    """
    A video reference allows the model to use the video as additional context for the output.
    """

    type: Required[Literal["video"]]

    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:video/mp4;base64,...`, up to 5MB) containing an encoded video. See
    [our docs](/assets/inputs#videos) on video inputs for more information.
    """


class Seedance2Mini(TypedDict, total=False):
    model: Required[Literal["seedance2_mini"]]

    prompt_text: Required[Annotated[str, PropertyInfo(alias="promptText")]]
    """
    A non-empty text prompt up to 10000 characters describing what should appear in
    the output.
    """

    audio: bool
    """Whether to generate audio for the video."""

    bitrate: Literal["standard", "high"]
    """Bitrate of the output video.

    `high` keeps more detail with fewer compression artifacts, at a larger file
    size. Defaults to `standard`.
    """

    duration: Union[int, Literal["auto"]]
    """Seconds of video to generate, or `auto` to let the model choose.

    `auto` is billed at the variant maximum up front; unused credits are refunded
    after the generation finishes.
    """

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
    """The resolution of the output video.

    Seedance 2.0 Mini supports 480p and 720p only.
    """

    reference_audio: Annotated[Iterable[Seedance2MiniReferenceAudio], PropertyInfo(alias="referenceAudio")]
    """An optional array of audio references.

    The total combined duration must not exceed 15 seconds.
    """

    references: Iterable[Seedance2MiniReference]
    """An optional array of image references (up to 9).

    See [our docs](/assets/inputs#images) on image inputs for more information.
    """

    reference_videos: Annotated[Iterable[Seedance2MiniReferenceVideo], PropertyInfo(alias="referenceVideos")]
    """An optional array of video references.

    The combined duration across all video references must not exceed 15 seconds.
    See [our docs](/assets/inputs#videos) on video inputs for more information.
    """

    seed: int
    """If unspecified, a random number is chosen.

    Varying the seed integer is a way to get different results for the same other
    request parameters. Using the same seed integer for an identical request will
    produce similar results.
    """


class Seedance2MiniReferenceAudio(TypedDict, total=False):
    """
    An audio reference allows the model to use the audio as additional context for the output.
    """

    type: Required[Literal["audio"]]

    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:audio/mp3;base64,...`, up to 5MB) containing an encoded audio. See
    [our docs](/assets/inputs#audio) on audio inputs for more information.
    """


class Seedance2MiniReference(TypedDict, total=False):
    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:image/png;base64,...`, up to 5MB) containing an encoded image. See
    [our docs](/assets/inputs#images) on image inputs for more information.
    """


class Seedance2MiniReferenceVideo(TypedDict, total=False):
    """
    A video reference allows the model to use the video as additional context for the output.
    """

    type: Required[Literal["video"]]

    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:video/mp4;base64,...`, up to 5MB) containing an encoded video. See
    [our docs](/assets/inputs#videos) on video inputs for more information.
    """


class GeminiOmniFlash(TypedDict, total=False):
    model: Required[Literal["gemini_omni_flash"]]

    prompt_text: Required[Annotated[str, PropertyInfo(alias="promptText")]]
    """A non-empty text prompt describing the video to generate."""

    duration: int
    """The duration of the output video in seconds, as a whole number from 3 to 10."""

    ratio: Literal["1280:720", "720:1280"]
    """
    The aspect ratio of the output video: `1280:720` (landscape) or `720:1280`
    (portrait).
    """


class GrokImagine1_5(TypedDict, total=False):
    model: Required[Literal["grok_imagine_1_5"]]

    prompt_text: Required[Annotated[str, PropertyInfo(alias="promptText")]]
    """A non-empty text prompt describing what should appear in the output."""

    duration: int
    """The number of seconds of duration for the output video."""

    ratio: Literal["1:1", "16:9", "9:16", "4:3", "3:4", "3:2", "2:3"]
    """The aspect ratio of the output video."""

    reference_audio: Annotated[Iterable[GrokImagine1_5ReferenceAudio], PropertyInfo(alias="referenceAudio")]
    """An optional array of audio references.

    Audio references require at least one image reference, and each clip must be
    between 3 and 15 seconds.
    """

    references: Iterable[GrokImagine1_5Reference]
    """An optional array of image references.

    Referenced images can be addressed in the prompt as [Image 1], [Image 2], and so
    on. See [our docs](/assets/inputs#images) on image inputs for more information.
    """

    resolution: Literal["480p", "720p", "1080p"]
    """The output resolution. Requests with image references are capped at 720p."""


class GrokImagine1_5ReferenceAudio(TypedDict, total=False):
    """
    An audio reference allows the model to drive the output with the supplied audio.
    """

    type: Required[Literal["audio"]]

    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:audio/mp3;base64,...`, up to 5MB) containing an encoded audio. See
    [our docs](/assets/inputs#audio) on audio inputs for more information.
    """


class GrokImagine1_5Reference(TypedDict, total=False):
    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:image/png;base64,...`, up to 5MB) containing an encoded image. See
    [our docs](/assets/inputs#images) on image inputs for more information.
    """


class Wan3(TypedDict, total=False):
    model: Required[Literal["wan3"]]

    prompt_text: Required[Annotated[str, PropertyInfo(alias="promptText")]]
    """A non-empty text prompt describing what should appear in the output."""

    audio: bool
    """Whether to generate audio with the video."""

    duration: int
    """The number of seconds of duration for the output video."""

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
    """The resolution of the output video, as `<width>:<height>`.

    Keyframe image-to-video requests must use `auto_480p`, `auto_720p`, or
    `auto_1080p` because their aspect ratio follows the first frame.
    """

    reference_audio: Annotated[Iterable[Wan3ReferenceAudio], PropertyInfo(alias="referenceAudio")]
    """An optional array of audio references.

    The total combined duration must not exceed 15 seconds.
    """

    references: Iterable[Wan3Reference]
    """An optional array of image references (up to 10).

    See [our docs](/assets/inputs#images) on image inputs for more information.
    """

    reference_videos: Annotated[Iterable[Wan3ReferenceVideo], PropertyInfo(alias="referenceVideos")]
    """An optional array of video references.

    The combined duration across all video references must not exceed 15 seconds.
    See [our docs](/assets/inputs#videos) on video inputs for more information.
    """


class Wan3ReferenceAudio(TypedDict, total=False):
    """
    An audio reference allows the model to use the audio as additional context for the output.
    """

    type: Required[Literal["audio"]]

    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:audio/mp3;base64,...`, up to 5MB) containing an encoded audio. See
    [our docs](/assets/inputs#audio) on audio inputs for more information.
    """


class Wan3Reference(TypedDict, total=False):
    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:image/png;base64,...`, up to 5MB) containing an encoded image. See
    [our docs](/assets/inputs#images) on image inputs for more information.
    """


class Wan3ReferenceVideo(TypedDict, total=False):
    """
    A video reference allows the model to use the video as additional context for the output.
    """

    type: Required[Literal["video"]]

    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:video/mp4;base64,...`, up to 5MB) containing an encoded video. See
    [our docs](/assets/inputs#videos) on video inputs for more information.
    """


class GeminiOmniFlash1_1(TypedDict, total=False):
    model: Required[Literal["gemini_omni_flash_1.1"]]

    prompt_text: Required[Annotated[str, PropertyInfo(alias="promptText")]]
    """A non-empty text prompt describing the video to generate."""

    duration: Union[Literal["auto"], int]
    """The duration of the output video in seconds.

    Use "auto" to let the model choose a duration. Numeric durations must be between
    3 and 10 seconds.
    """

    ratio: Literal["640:360", "360:640", "1280:720", "720:1280", "1920:1080", "1080:1920", "3840:2160", "2160:3840"]
    """The resolution and aspect ratio of the output video."""

    references: Iterable[GeminiOmniFlash1_1Reference]

    reference_videos: Annotated[Iterable[GeminiOmniFlash1_1ReferenceVideo], PropertyInfo(alias="referenceVideos")]


class GeminiOmniFlash1_1Reference(TypedDict, total=False):
    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:image/png;base64,...`, up to 5MB) containing an encoded image. See
    [our docs](/assets/inputs#images) on image inputs for more information.
    """


class GeminiOmniFlash1_1ReferenceVideo(TypedDict, total=False):
    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:video/mp4;base64,...`, up to 5MB) containing an encoded video. See
    [our docs](/assets/inputs#videos) on video inputs for more information.
    """


class Wan3Prime(TypedDict, total=False):
    model: Required[Literal["wan3_prime"]]

    prompt_text: Required[Annotated[str, PropertyInfo(alias="promptText")]]
    """A non-empty text prompt describing what should appear in the output."""

    audio: bool
    """Whether to generate audio with the video."""

    duration: int
    """The number of seconds of duration for the output video."""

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
    """The resolution of the output video, as `<width>:<height>`.

    Keyframe image-to-video requests must use `auto_480p`, `auto_720p`, or
    `auto_1080p` because their aspect ratio follows the first frame.
    """

    reference_audio: Annotated[Iterable[Wan3PrimeReferenceAudio], PropertyInfo(alias="referenceAudio")]
    """An optional array of audio references.

    The total combined duration must not exceed 15 seconds.
    """

    references: Iterable[Wan3PrimeReference]
    """An optional array of image references (up to 10).

    See [our docs](/assets/inputs#images) on image inputs for more information.
    """

    reference_videos: Annotated[Iterable[Wan3PrimeReferenceVideo], PropertyInfo(alias="referenceVideos")]
    """An optional array of video references.

    The combined duration across all video references must not exceed 15 seconds.
    See [our docs](/assets/inputs#videos) on video inputs for more information.
    """


class Wan3PrimeReferenceAudio(TypedDict, total=False):
    """
    An audio reference allows the model to use the audio as additional context for the output.
    """

    type: Required[Literal["audio"]]

    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:audio/mp3;base64,...`, up to 5MB) containing an encoded audio. See
    [our docs](/assets/inputs#audio) on audio inputs for more information.
    """


class Wan3PrimeReference(TypedDict, total=False):
    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:image/png;base64,...`, up to 5MB) containing an encoded image. See
    [our docs](/assets/inputs#images) on image inputs for more information.
    """


class Wan3PrimeReferenceVideo(TypedDict, total=False):
    """
    A video reference allows the model to use the video as additional context for the output.
    """

    type: Required[Literal["video"]]

    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:video/mp4;base64,...`, up to 5MB) containing an encoded video. See
    [our docs](/assets/inputs#videos) on video inputs for more information.
    """


class H3Max(TypedDict, total=False):
    model: Required[Literal["h3_max"]]

    prompt_text: Required[Annotated[str, PropertyInfo(alias="promptText")]]
    """A non-empty text prompt describing what should appear in the output."""

    duration: int
    """The number of seconds of duration for the output video."""

    prompt_expansion_mode: Annotated[
        Literal["disabled", "balanced", "quality"], PropertyInfo(alias="promptExpansionMode")
    ]
    """How the model rewrites the prompt before generating.

    disabled keeps the prompt as written. balanced (the default) does a short
    rewrite. quality spends extra time rewriting for a stronger result.
    """

    resolution: Literal["480p", "768p"]
    """The output resolution. MiniMax H3 Max supports 480p and 768p."""

    seed: int
    """If unspecified, a random number is chosen.

    Identical results also need promptExpansionMode set to disabled; balanced and
    quality rewrite the prompt and will not repeat.
    """


class Seedance2_5(TypedDict, total=False):
    model: Required[Literal["seedance2_5"]]

    audio: bool
    """Whether to generate audio for the video. Defaults to `true`."""

    draft: bool
    """Generate a cheap 480p preview instead of a full-quality video.

    The returned task ID can later be enhanced to a 1080p video with the same
    content by passing it as `draftTaskId` to `text_to_video`. Drafts can be
    enhanced within 7 days of creation. Defaults to false.
    """

    draft_task_id: Annotated[str, PropertyInfo(alias="draftTaskId")]
    """The ID of a succeeded draft task to enhance to 1080p.

    The draft is regenerated with its original prompt, references, and settings, so
    no other generation fields may be provided.
    """

    duration: Union[int, Literal["auto"]]
    """Seconds of video to generate, or `auto` to let the model choose.

    `auto` is billed at the variant maximum up front; unused credits are refunded
    after the generation finishes. Defaults to 5.
    """

    output_format: Annotated[Literal["mp4", "mov"], PropertyInfo(alias="outputFormat")]
    """Container for the output video.

    `mov` keeps high colour precision for grading and compositing. Defaults to
    `mp4`. Draft mode only supports `mp4`.
    """

    prompt_text: Annotated[str, PropertyInfo(alias="promptText")]
    """
    An optional text prompt up to 15000 characters describing what should appear in
    the output.
    """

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
    """The resolution of the output video.

    Seedance 2.5 supports 480p, 720p, 1080p, and 4K. Defaults to `1280:720`.
    """

    reference_audio: Annotated[Iterable[Seedance2_5ReferenceAudio], PropertyInfo(alias="referenceAudio")]
    """An optional array of audio references.

    The total combined duration must be less than 30 seconds.
    """

    references: Iterable[Seedance2_5Reference]
    """An optional array of image references (up to 30).

    See [our docs](/assets/inputs#images) on image inputs for more information.
    """

    reference_videos: Annotated[Iterable[Seedance2_5ReferenceVideo], PropertyInfo(alias="referenceVideos")]
    """An optional array of video references.

    The combined duration across all video references must not exceed 30 seconds.
    See [our docs](/assets/inputs#videos) on video inputs for more information.
    """

    seed: int
    """If unspecified, a random number is chosen.

    Varying the seed integer is a way to get different results for the same other
    request parameters. Using the same seed integer for an identical request will
    produce similar results.
    """


class Seedance2_5ReferenceAudio(TypedDict, total=False):
    """
    An audio reference allows the model to use the audio as additional context for the output.
    """

    type: Required[Literal["audio"]]

    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:audio/mp3;base64,...`, up to 5MB) containing an encoded audio. See
    [our docs](/assets/inputs#audio) on audio inputs for more information.
    """


class Seedance2_5Reference(TypedDict, total=False):
    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:image/png;base64,...`, up to 5MB) containing an encoded image. See
    [our docs](/assets/inputs#images) on image inputs for more information.
    """


class Seedance2_5ReferenceVideo(TypedDict, total=False):
    """
    A video reference allows the model to use the video as additional context for the output.
    """

    type: Required[Literal["video"]]

    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:video/mp4;base64,...`, up to 5MB) containing an encoded video. See
    [our docs](/assets/inputs#videos) on video inputs for more information.
    """


class GrokImagine1_5Lite(TypedDict, total=False):
    model: Required[Literal["grok_imagine_1_5_lite"]]

    prompt_text: Required[Annotated[str, PropertyInfo(alias="promptText")]]
    """A non-empty text prompt describing what should appear in the output."""

    duration: int
    """The number of seconds of duration for the output video."""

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
    """The resolution of the output video.

    The 1080p sizes are rendered at 720p and upscaled.
    """


class Kling4(TypedDict, total=False):
    model: Required[Literal["kling_4"]]

    prompt_text: Required[Annotated[str, PropertyInfo(alias="promptText")]]
    """A text prompt describing what should happen in the video."""

    duration: int
    """The duration of the output video in seconds."""

    hdr: bool
    """Generate 10-bit HDR output.

    Requires a 1080p or 4K ratio. Additional charges apply per output second.
    Defaults to false.
    """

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
    """The target output size.

    Use a pixel ratio such as `1280:720` or `auto_720p` / `auto_1080p` / `auto_4k`
    for adaptive framing.
    """

    references: Iterable[Kling4Reference]
    """Images of characters, objects or styles to use in the video.

    Up to 10 images in total, frames included.
    """

    reference_videos: Annotated[Iterable[object], PropertyInfo(alias="referenceVideos")]
    """
    Up to 5 videos whose style, motion or camera work should guide the output,
    together at most 30 seconds long.
    """


class Kling4Reference(TypedDict, total=False):
    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:image/png;base64,...`, up to 5MB) containing an encoded image. See
    [our docs](/assets/inputs#images) on image inputs for more information.
    """


class GeminiOmniFlash1_2(TypedDict, total=False):
    model: Required[Literal["gemini_omni_flash_1.2"]]

    prompt_text: Required[Annotated[str, PropertyInfo(alias="promptText")]]
    """A non-empty text prompt describing the video to generate."""

    duration: Union[Literal["auto"], int]
    """The duration of the output video in seconds.

    Use "auto" to let the model choose a duration. Numeric durations must be between
    3 and 15 seconds.
    """

    ratio: Literal["640:360", "360:640", "1280:720", "720:1280", "1920:1080", "1080:1920", "3840:2160", "2160:3840"]
    """The resolution and aspect ratio of the output video."""

    references: Iterable[GeminiOmniFlash1_2Reference]

    reference_videos: Annotated[Iterable[GeminiOmniFlash1_2ReferenceVideo], PropertyInfo(alias="referenceVideos")]


class GeminiOmniFlash1_2Reference(TypedDict, total=False):
    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:image/png;base64,...`, up to 5MB) containing an encoded image. See
    [our docs](/assets/inputs#images) on image inputs for more information.
    """


class GeminiOmniFlash1_2ReferenceVideo(TypedDict, total=False):
    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:video/mp4;base64,...`, up to 5MB) containing an encoded video. See
    [our docs](/assets/inputs#videos) on video inputs for more information.
    """


class Kling4Flash(TypedDict, total=False):
    model: Required[Literal["kling_4_flash"]]

    prompt_text: Required[Annotated[str, PropertyInfo(alias="promptText")]]
    """A text prompt describing what should happen in the video."""

    duration: int
    """The duration of the output video in seconds."""

    ratio: Literal["1280:720", "720:1280", "960:960", "1464:628", "auto_720p", "940:940", "1460:624"]
    """The output size, or auto_720p for adaptive framing.

    Legacy values 940:940 and 1460:624 are accepted as aliases for 960:960 and
    1464:628, respectively.
    """

    references: Iterable[Kling4FlashReference]

    reference_videos: Annotated[Iterable[Kling4FlashReferenceVideo], PropertyInfo(alias="referenceVideos")]


class Kling4FlashReference(TypedDict, total=False):
    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:image/png;base64,...`, up to 5MB) containing an encoded image. See
    [our docs](/assets/inputs#images) on image inputs for more information.
    """


class Kling4FlashReferenceVideo(TypedDict, total=False):
    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:video/mp4;base64,...`, up to 5MB) containing an encoded video. See
    [our docs](/assets/inputs#videos) on video inputs for more information.
    """


class Hailuo3Highspeed(TypedDict, total=False):
    model: Required[Literal["hailuo3_highspeed"]]

    prompt_text: Required[Annotated[str, PropertyInfo(alias="promptText")]]
    """The text prompt describing the output video."""

    duration: int

    ratio: Literal["adaptive", "21:9", "16:9", "4:3", "1:1", "3:4", "9:16"]

    reference_audio: Annotated[Iterable[Hailuo3HighspeedReferenceAudio], PropertyInfo(alias="referenceAudio")]

    references: Iterable[Hailuo3HighspeedReference]

    reference_videos: Annotated[Iterable[Hailuo3HighspeedReferenceVideo], PropertyInfo(alias="referenceVideos")]

    resolution: Literal["480p", "768p"]
    """The output video resolution."""


class Hailuo3HighspeedReferenceAudio(TypedDict, total=False):
    type: Required[Literal["audio"]]

    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:audio/mp3;base64,...`, up to 5MB) containing an encoded audio. See
    [our docs](/assets/inputs#audio) on audio inputs for more information.
    """


class Hailuo3HighspeedReference(TypedDict, total=False):
    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:image/png;base64,...`, up to 5MB) containing an encoded image. See
    [our docs](/assets/inputs#images) on image inputs for more information.
    """


class Hailuo3HighspeedReferenceVideo(TypedDict, total=False):
    type: Required[Literal["video"]]

    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:video/mp4;base64,...`, up to 5MB) containing an encoded video. See
    [our docs](/assets/inputs#videos) on video inputs for more information.
    """


class Hailuo3Lite(TypedDict, total=False):
    model: Required[Literal["hailuo3_lite"]]

    prompt_text: Required[Annotated[str, PropertyInfo(alias="promptText")]]
    """The text prompt describing the output video."""

    duration: int

    ratio: Literal["21:9", "16:9", "4:3", "1:1", "3:4", "9:16"]

    reference_audio: Annotated[Iterable[Hailuo3LiteReferenceAudio], PropertyInfo(alias="referenceAudio")]

    references: Iterable[Hailuo3LiteReference]

    reference_videos: Annotated[Iterable[Hailuo3LiteReferenceVideo], PropertyInfo(alias="referenceVideos")]

    resolution: Literal["480p", "768p"]
    """The output video resolution."""


class Hailuo3LiteReferenceAudio(TypedDict, total=False):
    type: Required[Literal["audio"]]

    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:audio/mp3;base64,...`, up to 5MB) containing an encoded audio. See
    [our docs](/assets/inputs#audio) on audio inputs for more information.
    """


class Hailuo3LiteReference(TypedDict, total=False):
    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:image/png;base64,...`, up to 5MB) containing an encoded image. See
    [our docs](/assets/inputs#images) on image inputs for more information.
    """


class Hailuo3LiteReferenceVideo(TypedDict, total=False):
    type: Required[Literal["video"]]

    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:video/mp4;base64,...`, up to 5MB) containing an encoded video. See
    [our docs](/assets/inputs#videos) on video inputs for more information.
    """


class Seedance2_5Flash(TypedDict, total=False):
    model: Required[Literal["seedance2_5_flash"]]

    audio: bool
    """Whether to generate audio for the video. Defaults to `true`."""

    duration: Union[int, Literal["auto"]]
    """Seconds of video to generate, or `auto` to let the model choose.

    `auto` is billed at the variant maximum up front; unused credits are refunded
    after the generation finishes. Defaults to 5.
    """

    output_format: Annotated[Literal["mp4", "mov"], PropertyInfo(alias="outputFormat")]
    """Container for the output video.

    `mov` keeps high colour precision for grading and compositing. Defaults to
    `mp4`.
    """

    prompt_text: Annotated[str, PropertyInfo(alias="promptText")]
    """
    An optional text prompt up to 15000 characters describing what should appear in
    the output.
    """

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
    """The resolution of the output video.

    Seedance 2.5 Flash supports 480p and 720p. Defaults to `1280:720`.
    """

    reference_audio: Annotated[Iterable[Seedance2_5FlashReferenceAudio], PropertyInfo(alias="referenceAudio")]
    """An optional array of audio references.

    The total combined duration must be less than 30 seconds.
    """

    references: Iterable[Seedance2_5FlashReference]
    """An optional array of image references (up to 10).

    See [our docs](/assets/inputs#images) on image inputs for more information.
    """

    reference_videos: Annotated[Iterable[Seedance2_5FlashReferenceVideo], PropertyInfo(alias="referenceVideos")]
    """An optional array of video references.

    The combined duration across all video references must not exceed 30 seconds.
    See [our docs](/assets/inputs#videos) on video inputs for more information.
    """

    seed: int
    """If unspecified, a random number is chosen.

    Varying the seed integer is a way to get different results for the same other
    request parameters. Using the same seed integer for an identical request will
    produce similar results.
    """


class Seedance2_5FlashReferenceAudio(TypedDict, total=False):
    """
    An audio reference allows the model to use the audio as additional context for the output.
    """

    type: Required[Literal["audio"]]

    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:audio/mp3;base64,...`, up to 5MB) containing an encoded audio. See
    [our docs](/assets/inputs#audio) on audio inputs for more information.
    """


class Seedance2_5FlashReference(TypedDict, total=False):
    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:image/png;base64,...`, up to 5MB) containing an encoded image. See
    [our docs](/assets/inputs#images) on image inputs for more information.
    """


class Seedance2_5FlashReferenceVideo(TypedDict, total=False):
    """
    A video reference allows the model to use the video as additional context for the output.
    """

    type: Required[Literal["video"]]

    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:video/mp4;base64,...`, up to 5MB) containing an encoded video. See
    [our docs](/assets/inputs#videos) on video inputs for more information.
    """


class Happywan(TypedDict, total=False):
    model: Required[Literal["happywan"]]

    prompt_text: Required[Annotated[str, PropertyInfo(alias="promptText")]]
    """A text prompt describing the output.

    Refer to inputs as Image 1, Video 1 or Audio 1, numbered in the order you add
    each type.
    """

    audio: bool
    """Whether to generate audio with the video."""

    duration: int
    """The number of seconds of duration for the output video."""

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
    """
    The resolution of the output video, as `<width>:<height>`, or `auto_480p`,
    `auto_720p` or `auto_1080p` to follow the framing of the inputs at that quality
    tier.
    """

    reference_audio: Annotated[Iterable[HappywanReferenceAudio], PropertyInfo(alias="referenceAudio")]
    """An optional array of audio references, each 2 to 45 seconds long.

    The combined duration across all audio references must not exceed 45 seconds.
    """

    references: Iterable[HappywanReference]
    """Images of characters, objects or styles to use in the video (up to 50).

    See [our docs](/assets/inputs#images) on image inputs for more information.
    """

    reference_videos: Annotated[Iterable[HappywanReferenceVideo], PropertyInfo(alias="referenceVideos")]
    """An optional array of video references, each 2 to 45 seconds long.

    The combined duration across all video references must not exceed 45 seconds.
    See [our docs](/assets/inputs#videos) on video inputs for more information.
    """


class HappywanReferenceAudio(TypedDict, total=False):
    """
    An audio reference allows the model to use the audio as additional context for the output.
    """

    type: Required[Literal["audio"]]

    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:audio/mp3;base64,...`, up to 5MB) containing an encoded audio. See
    [our docs](/assets/inputs#audio) on audio inputs for more information.
    """


class HappywanReference(TypedDict, total=False):
    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:image/png;base64,...`, up to 5MB) containing an encoded image. See
    [our docs](/assets/inputs#images) on image inputs for more information.
    """


class HappywanReferenceVideo(TypedDict, total=False):
    """
    A video reference allows the model to use the video as additional context for the output.
    """

    type: Required[Literal["video"]]

    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:video/mp4;base64,...`, up to 5MB) containing an encoded video. See
    [our docs](/assets/inputs#videos) on video inputs for more information.
    """


class HappywanPrime(TypedDict, total=False):
    model: Required[Literal["happywan_prime"]]

    prompt_text: Required[Annotated[str, PropertyInfo(alias="promptText")]]
    """A text prompt describing the output.

    Refer to inputs as Image 1, Video 1 or Audio 1, numbered in the order you add
    each type.
    """

    audio: bool
    """Whether to generate audio with the video."""

    duration: int
    """The number of seconds of duration for the output video."""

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
    """
    The resolution of the output video, as `<width>:<height>`, or `auto_480p`,
    `auto_720p` or `auto_1080p` to follow the framing of the inputs at that quality
    tier.
    """

    reference_audio: Annotated[Iterable[HappywanPrimeReferenceAudio], PropertyInfo(alias="referenceAudio")]
    """An optional array of audio references, each 2 to 45 seconds long.

    The combined duration across all audio references must not exceed 45 seconds.
    """

    references: Iterable[HappywanPrimeReference]
    """Images of characters, objects or styles to use in the video (up to 50).

    See [our docs](/assets/inputs#images) on image inputs for more information.
    """

    reference_videos: Annotated[Iterable[HappywanPrimeReferenceVideo], PropertyInfo(alias="referenceVideos")]
    """An optional array of video references, each 2 to 45 seconds long.

    The combined duration across all video references must not exceed 45 seconds.
    See [our docs](/assets/inputs#videos) on video inputs for more information.
    """


class HappywanPrimeReferenceAudio(TypedDict, total=False):
    """
    An audio reference allows the model to use the audio as additional context for the output.
    """

    type: Required[Literal["audio"]]

    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:audio/mp3;base64,...`, up to 5MB) containing an encoded audio. See
    [our docs](/assets/inputs#audio) on audio inputs for more information.
    """


class HappywanPrimeReference(TypedDict, total=False):
    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:image/png;base64,...`, up to 5MB) containing an encoded image. See
    [our docs](/assets/inputs#images) on image inputs for more information.
    """


class HappywanPrimeReferenceVideo(TypedDict, total=False):
    """
    A video reference allows the model to use the video as additional context for the output.
    """

    type: Required[Literal["video"]]

    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:video/mp4;base64,...`, up to 5MB) containing an encoded video. See
    [our docs](/assets/inputs#videos) on video inputs for more information.
    """


TextToVideoCreateParams: TypeAlias = Union[
    Gen4_5,
    Veo3_1,
    Veo3_1Fast,
    KlingO3_4k,
    Hailuo3,
    Kling3_0_4k,
    Happyhorse1_0,
    Kling2_5TurboPro,
    Kling3_0Pro,
    Kling3_0Standard,
    KlingO3Pro,
    KlingO3Standard,
    Seedance2,
    Seedance2Fast,
    Seedance2Mini,
    GeminiOmniFlash,
    GrokImagine1_5,
    Wan3,
    GeminiOmniFlash1_1,
    Wan3Prime,
    H3Max,
    Seedance2_5,
    GrokImagine1_5Lite,
    Kling4,
    GeminiOmniFlash1_2,
    Kling4Flash,
    Hailuo3Highspeed,
    Hailuo3Lite,
    Seedance2_5Flash,
    Happywan,
    HappywanPrime,
]
