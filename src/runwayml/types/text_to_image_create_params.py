# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union, Iterable
from typing_extensions import Literal, Required, Annotated, TypeAlias, TypedDict

from .._types import SequenceNotStr
from .._utils import PropertyInfo

__all__ = [
    "TextToImageCreateParams",
    "Gen4ImageTurbo",
    "Gen4ImageTurboReferenceImage",
    "Gen4ImageTurboContentModeration",
    "Gen4Image",
    "Gen4ImageContentModeration",
    "Gen4ImageReferenceImage",
    "GptImage2",
    "GptImage2ReferenceImage",
    "GeminiImage3_1Flash",
    "GeminiImage3_1FlashReferenceImage",
    "MuseImage",
    "MuseImageReferenceImage",
    "Seedream5Pro",
    "Seedream5ProReferenceImage",
    "Seedream5Lite",
    "Seedream5LiteReferenceImage",
    "GrokImagineImage2",
    "GrokImagineImage2ReferenceImage",
    "GeminiImage3_1FlashLite",
    "GeminiImage3_1FlashLiteReferenceImage",
    "GeminiImage3Pro",
    "GeminiImage3ProReferenceImage",
    "GptImage2_5Flare",
    "GptImage2_5FlareReferenceImage",
    "GptImage2_5Sunburst",
    "GptImage2_5SunburstReferenceImage",
    "BriaFibo1_5",
    "BriaFibo1_5ReferenceImage",
    "BriaFiboEdit1_5",
    "BriaFiboEdit1_5ReferenceImage",
    "Ideogram4_0",
    "Ideogram4_0ReferenceImage",
    "Ideogram4_5",
    "Ideogram4_5ReferenceImage",
    "Seedream5Flash",
    "Seedream5FlashReferenceImage",
    "NanoBanana2_1",
    "NanoBanana2_1ReferenceImage",
    "RecraftV4_1Flash",
    "RecraftV4_1Vector",
    "IdeogramVector",
    "IdeogramVectorReferenceImage",
    "GptImage2_6Sunburst",
    "GptImage2_6SunburstReferenceImage",
    "GptImage2_6Flare",
    "GptImage2_6FlareReferenceImage",
    "Seedream5ProLayers",
    "Seedream5ProLayersReferenceImage",
    "Seedream5_5",
    "Seedream5_5ReferenceImage",
    "Seedream5_5Layers",
    "Seedream5_5LayersReferenceImage",
    "MinimaxH3Image",
    "MinimaxH3ImageReferenceImage",
    "Gemini2_5Flash",
    "Gemini2_5FlashReferenceImage",
    "Ideogram4_6",
    "Ideogram4_6ReferenceImage",
]


class Gen4ImageTurbo(TypedDict, total=False):
    model: Required[Literal["gen4_image_turbo"]]

    prompt_text: Required[Annotated[str, PropertyInfo(alias="promptText")]]
    """A non-empty string up to 1000 characters (measured in UTF-16 code units).

    This should describe in detail what should appear in the output.
    """

    ratio: Required[
        Literal[
            "1024:1024",
            "1080:1080",
            "1168:880",
            "1360:768",
            "1440:1080",
            "1080:1440",
            "1808:768",
            "1920:1080",
            "1080:1920",
            "2112:912",
            "1280:720",
            "720:1280",
            "720:720",
            "960:720",
            "720:960",
            "1680:720",
        ]
    ]
    """The resolution of the output image."""

    reference_images: Required[Annotated[Iterable[Gen4ImageTurboReferenceImage], PropertyInfo(alias="referenceImages")]]
    """
    An array of one to three images to be used as references for the generated image
    output.
    """

    content_moderation: Annotated[Gen4ImageTurboContentModeration, PropertyInfo(alias="contentModeration")]
    """Settings that affect the behavior of the content moderation system."""

    seed: int
    """If unspecified, a random number is chosen.

    Varying the seed integer is a way to get different results for the same other
    request parameters. Using the same seed integer for an identical request will
    produce similar results.
    """


class Gen4ImageTurboReferenceImage(TypedDict, total=False):
    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:image/png;base64,...`, up to 5MB) containing an encoded image. See
    [our docs](/assets/inputs#images) on image inputs for more information.
    """

    tag: str
    """A tag to identify the reference image.

    This is used to reference the image in prompt text. Must be 3-16 characters,
    start with a letter, and use only letters, digits, and underscores (no hyphens
    or other punctuation).
    """


class Gen4ImageTurboContentModeration(TypedDict, total=False):
    """Settings that affect the behavior of the content moderation system."""

    public_figure_threshold: Annotated[Literal["auto", "low"], PropertyInfo(alias="publicFigureThreshold")]
    """
    When set to `low`, the content moderation system will be less strict about
    preventing generations that include recognizable public figures.
    """


class Gen4Image(TypedDict, total=False):
    model: Required[Literal["gen4_image"]]

    prompt_text: Required[Annotated[str, PropertyInfo(alias="promptText")]]
    """A non-empty string up to 1000 characters (measured in UTF-16 code units).

    This should describe in detail what should appear in the output.
    """

    ratio: Required[
        Literal[
            "1024:1024",
            "1080:1080",
            "1168:880",
            "1360:768",
            "1440:1080",
            "1080:1440",
            "1808:768",
            "1920:1080",
            "1080:1920",
            "2112:912",
            "1280:720",
            "720:1280",
            "720:720",
            "960:720",
            "720:960",
            "1680:720",
        ]
    ]
    """The resolution of the output image."""

    content_moderation: Annotated[Gen4ImageContentModeration, PropertyInfo(alias="contentModeration")]
    """Settings that affect the behavior of the content moderation system."""

    reference_images: Annotated[Iterable[Gen4ImageReferenceImage], PropertyInfo(alias="referenceImages")]
    """
    An array of up to three images to be used as references for the generated image
    output.
    """

    seed: int
    """If unspecified, a random number is chosen.

    Varying the seed integer is a way to get different results for the same other
    request parameters. Using the same seed integer for an identical request will
    produce similar results.
    """


class Gen4ImageContentModeration(TypedDict, total=False):
    """Settings that affect the behavior of the content moderation system."""

    public_figure_threshold: Annotated[Literal["auto", "low"], PropertyInfo(alias="publicFigureThreshold")]
    """
    When set to `low`, the content moderation system will be less strict about
    preventing generations that include recognizable public figures.
    """


class Gen4ImageReferenceImage(TypedDict, total=False):
    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:image/png;base64,...`, up to 5MB) containing an encoded image. See
    [our docs](/assets/inputs#images) on image inputs for more information.
    """

    tag: str
    """A tag to identify the reference image.

    This is used to reference the image in prompt text. Must be 3-16 characters,
    start with a letter, and use only letters, digits, and underscores (no hyphens
    or other punctuation).
    """


class GptImage2(TypedDict, total=False):
    model: Required[Literal["gpt_image_2"]]

    prompt_text: Required[Annotated[str, PropertyInfo(alias="promptText")]]
    """A non-empty string up to 32,000 characters describing the desired image."""

    ratio: Required[
        Literal[
            "2048:880",
            "1920:1088",
            "1920:1280",
            "1920:1440",
            "1920:1536",
            "1920:1920",
            "1536:1920",
            "1440:1920",
            "1280:1920",
            "1088:1920",
            "2912:1248",
            "2560:1440",
            "2560:1712",
            "2560:1920",
            "2560:2048",
            "2560:2560",
            "2048:2560",
            "1920:2560",
            "1712:2560",
            "1440:2560",
            "3840:1648",
            "3840:2160",
            "3504:2336",
            "3264:2448",
            "3200:2560",
            "2880:2880",
            "2560:3200",
            "2448:3264",
            "2336:3504",
            "2160:3840",
            "auto",
        ]
    ]
    """The resolution of the output image, expressed as `<width>:<height>`.

    Use `auto` to let the model choose.
    """

    background: Literal["transparent", "opaque", "auto"]
    """Background treatment.

    Defaults to `auto`, which lets the model pick. Use `transparent` to generate a
    PNG with an alpha-channel background.
    """

    output_count: Annotated[int, PropertyInfo(alias="outputCount")]
    """The number of images to generate (1-10).

    Increasing this number will affect the number of credits consumed by the
    generation.
    """

    quality: Literal["low", "medium", "high", "auto"]
    """Rendering quality. Higher qualities consume more credits. Defaults to `high`."""

    reference_images: Annotated[Iterable[GptImage2ReferenceImage], PropertyInfo(alias="referenceImages")]
    """
    An array of up to 16 images to be used as references for the generated image
    output. No two images may share the same tag.
    """


class GptImage2ReferenceImage(TypedDict, total=False):
    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:image/png;base64,...`, up to 5MB) containing an encoded image. See
    [our docs](/assets/inputs#images) on image inputs for more information.
    """

    tag: str
    """An optional label for the reference image.

    Tags are not sent to the model and cannot be used to reference images in prompt
    text. Instead, refer to images by their order in this array (for example, "the
    first image" or "the second image"). Must be 3-16 characters, start with a
    letter, and use only letters, digits, and underscores (no hyphens or other
    punctuation).
    """


class GeminiImage3_1Flash(TypedDict, total=False):
    model: Required[Literal["gemini_image3.1_flash"]]

    prompt_text: Required[Annotated[str, PropertyInfo(alias="promptText")]]
    """This should describe in detail what should appear in the output."""

    ratio: Required[
        Literal[
            "512:512",
            "416:624",
            "624:416",
            "432:592",
            "592:432",
            "448:576",
            "576:448",
            "384:672",
            "672:384",
            "768:336",
            "256:1024",
            "1024:256",
            "176:1408",
            "1408:176",
            "1024:1024",
            "832:1248",
            "1248:832",
            "864:1184",
            "1184:864",
            "896:1152",
            "1152:896",
            "768:1344",
            "1344:768",
            "1536:672",
            "512:2048",
            "2048:512",
            "352:2816",
            "2816:352",
            "2048:2048",
            "1696:2528",
            "2528:1696",
            "1792:2400",
            "2400:1792",
            "1856:2304",
            "2304:1856",
            "1536:2752",
            "2752:1536",
            "3168:1344",
            "1024:4096",
            "4096:1024",
            "704:5632",
            "5632:704",
            "4096:4096",
            "3392:5056",
            "5056:3392",
            "3584:4800",
            "4800:3584",
            "3712:4608",
            "4608:3712",
            "3072:5504",
            "5504:3072",
            "6336:2688",
            "2048:8192",
            "8192:2048",
            "1408:11264",
            "11264:1408",
        ]
    ]
    """The resolution of the output image."""

    output_count: Annotated[Literal[1, 4], PropertyInfo(alias="outputCount")]
    """The number of images to generate.

    Increasing this number will affect the number of credits consumed by the
    generation. Up to four images can be generated at once.
    """

    reference_images: Annotated[Iterable[GeminiImage3_1FlashReferenceImage], PropertyInfo(alias="referenceImages")]
    """
    An array of up to 14 images to be used as references for the generated image
    output. Up to five of those images can pass `subject: "human"` to maintain
    character consistency, and up to nine of those images can pass
    `subject: "object"` with high-fidelity images of objects to include in the
    output.
    """


class GeminiImage3_1FlashReferenceImage(TypedDict, total=False):
    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:image/png;base64,...`, up to 5MB) containing an encoded image. See
    [our docs](/assets/inputs#images) on image inputs for more information.
    """

    subject: Literal["object", "human"]
    """
    Whether this is a reference of a human subject (for character consistency) or an
    object that appears in the output.
    """

    tag: str
    """A tag to identify the reference image.

    This is used to reference the image in prompt text. Must be 3-16 characters,
    start with a letter, and use only letters, digits, and underscores (no hyphens
    or other punctuation).
    """


class MuseImage(TypedDict, total=False):
    model: Required[Literal["muse_image"]]

    prompt_text: Required[Annotated[str, PropertyInfo(alias="promptText")]]
    """A non-empty text prompt describing what should appear in the output image."""

    ratio: Required[
        Literal[
            "2352:1008",
            "2016:1152",
            "1920:1280",
            "1792:1344",
            "1600:1600",
            "1344:1792",
            "1280:1920",
            "1152:2016",
            "auto",
        ]
    ]
    """The resolution of the output image, expressed as `<width>:<height>`.

    Use `auto` to let the model choose the framing from the prompt.
    """

    output_count: Annotated[int, PropertyInfo(alias="outputCount")]
    """The number of images to generate. Each image costs 1 credit."""

    output_format: Annotated[Literal["webp", "png", "jpeg"], PropertyInfo(alias="outputFormat")]
    """The file format of the output image. Defaults to png."""

    reference_images: Annotated[Iterable[MuseImageReferenceImage], PropertyInfo(alias="referenceImages")]
    """Up to 10 images to guide the generation.

    When provided, the model edits and combines them as your prompt describes
    instead of generating from the prompt alone.
    """


class MuseImageReferenceImage(TypedDict, total=False):
    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:image/png;base64,...`, up to 5MB) containing an encoded image. See
    [our docs](/assets/inputs#images) on image inputs for more information.
    """


class Seedream5Pro(TypedDict, total=False):
    model: Required[Literal["seedream5_pro"]]

    prompt_text: Required[Annotated[str, PropertyInfo(alias="promptText")]]
    """A non-empty string up to 4,000 characters describing the desired image."""

    ratio: Required[
        Literal[
            "1024:1024",
            "1184:896",
            "896:1184",
            "1376:768",
            "768:1376",
            "1296:864",
            "864:1296",
            "2048:2048",
            "2304:1728",
            "1728:2304",
            "2720:1530",
            "1530:2720",
            "2496:1664",
            "1664:2496",
            "auto_1k",
            "auto_2k",
        ]
    ]
    """The resolution of the output image, expressed as `<width>:<height>`.

    Use `auto_1k` or `auto_2k` to let the model pick aspect ratio at a fixed
    resolution tier.
    """

    grounding: bool
    """
    When true, enable live web search so the model can use current brand, trend, or
    event context. Default false for deterministic output.
    """

    output_count: Annotated[int, PropertyInfo(alias="outputCount")]
    """The number of images to generate.

    Increasing this number will affect the number of credits consumed by the
    generation.
    """

    output_format: Annotated[Literal["png", "jpeg"], PropertyInfo(alias="outputFormat")]
    """The file format of the output image. Defaults to png."""

    reference_images: Annotated[Iterable[Seedream5ProReferenceImage], PropertyInfo(alias="referenceImages")]
    """An array of reference images for multi-image fusion and interactive editing.

    Reference by upload order in prompt text (Figure 1, Figure 2, etc.).
    """


class Seedream5ProReferenceImage(TypedDict, total=False):
    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:image/png;base64,...`, up to 5MB) containing an encoded image. See
    [our docs](/assets/inputs#images) on image inputs for more information.
    """


class Seedream5Lite(TypedDict, total=False):
    model: Required[Literal["seedream5_lite"]]

    prompt_text: Required[Annotated[str, PropertyInfo(alias="promptText")]]
    """A non-empty string up to 4,000 characters describing the desired image."""

    ratio: Required[
        Union[
            Literal[
                "2048:2048",
                "2304:1728",
                "1728:2304",
                "2848:1600",
                "1600:2848",
                "2496:1664",
                "1664:2496",
                "3136:1344",
                "3072:3072",
                "3456:2592",
                "2592:3456",
                "4096:2304",
                "2304:4096",
                "3744:2496",
                "2496:3744",
                "4704:2016",
            ],
            str,
        ]
    ]
    """The resolution of the output image, expressed as `<width>:<height>`.

    Also accepts freeform sizes whose width\\**height is between 3686400 and 16777216
    pixels.
    """

    grounding: bool
    """
    When true, enable live web search so the model can use current brand, trend, or
    event context. Default false for deterministic output.
    """

    output_count: Annotated[int, PropertyInfo(alias="outputCount")]
    """The number of images to generate.

    Increasing this number will affect the number of credits consumed by the
    generation.
    """

    output_format: Annotated[Literal["png", "jpeg"], PropertyInfo(alias="outputFormat")]
    """The file format of the output image. Defaults to png."""

    reference_images: Annotated[Iterable[Seedream5LiteReferenceImage], PropertyInfo(alias="referenceImages")]
    """An array of reference images for multi-image fusion and interactive editing.

    Reference by upload order in prompt text (Figure 1, Figure 2, etc.).
    """


class Seedream5LiteReferenceImage(TypedDict, total=False):
    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:image/png;base64,...`, up to 5MB) containing an encoded image. See
    [our docs](/assets/inputs#images) on image inputs for more information.
    """


class GrokImagineImage2(TypedDict, total=False):
    model: Required[Literal["grok_imagine_image_2"]]

    prompt_text: Required[Annotated[str, PropertyInfo(alias="promptText")]]
    """A non-empty text prompt describing what should appear in the output image."""

    ratio: Required[
        Literal[
            "1024:1024",
            "1280:720",
            "720:1280",
            "1152:864",
            "864:1152",
            "1248:832",
            "832:1248",
            "1248:576",
            "576:1248",
            "1280:576",
            "576:1280",
            "1408:704",
            "704:1408",
            "2048:2048",
            "2816:1584",
            "1584:2816",
            "2368:1776",
            "1776:2368",
            "2496:1664",
            "1664:2496",
            "2912:1344",
            "1344:2912",
            "3200:1440",
            "1440:3200",
            "2912:1456",
            "1456:2912",
            "auto_1k",
            "auto_2k",
        ]
    ]
    """The resolution of the output image, expressed as `<width>:<height>`.

    2K ratios cost 2 additional credits per image. Use `auto_1k` or `auto_2k` to
    pick a resolution tier and let the model choose the framing from the prompt.
    """

    edit: bool
    """
    When true with exactly one reference image, edit that image directly instead of
    using it as a loose visual reference. With several reference images the prompt
    describes how they should be edited or combined. Requires at least one reference
    image.
    """

    output_count: Annotated[int, PropertyInfo(alias="outputCount")]
    """The number of images to generate.

    Increasing this number will affect the number of credits consumed by the
    generation.
    """

    quality: Literal["low", "medium"]
    """How much rendering effort the model spends on the output.

    Defaults to `medium`; `low` is faster and costs 2 fewer credits per image.
    """

    reference_images: Annotated[Iterable[GrokImagineImage2ReferenceImage], PropertyInfo(alias="referenceImages")]
    """Up to 3 images to guide the generation.

    Reference them from `promptText` to describe how each should be used. Each adds
    1 credit to the generation.
    """


class GrokImagineImage2ReferenceImage(TypedDict, total=False):
    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:image/png;base64,...`, up to 5MB) containing an encoded image. See
    [our docs](/assets/inputs#images) on image inputs for more information.
    """


class GeminiImage3_1FlashLite(TypedDict, total=False):
    model: Required[Literal["gemini_image3.1_flash_lite"]]

    prompt_text: Required[Annotated[str, PropertyInfo(alias="promptText")]]
    """This should describe in detail what should appear in the output."""

    ratio: Required[
        Literal[
            "1024:1024",
            "848:1264",
            "1264:848",
            "896:1200",
            "1200:896",
            "928:1152",
            "1152:928",
            "768:1376",
            "1376:768",
            "1584:672",
        ]
    ]
    """The resolution of the output image."""

    output_count: Annotated[Literal[1, 4], PropertyInfo(alias="outputCount")]
    """The number of images to generate.

    Increasing this number will affect the number of credits consumed by the
    generation. Up to four images can be generated at once.
    """

    reference_images: Annotated[Iterable[GeminiImage3_1FlashLiteReferenceImage], PropertyInfo(alias="referenceImages")]
    """
    An array of up to 14 images to be used as references for the generated image
    output. Up to five can pass `subject: "human"` and up to nine can pass
    `subject: "object"`.
    """


class GeminiImage3_1FlashLiteReferenceImage(TypedDict, total=False):
    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:image/png;base64,...`, up to 5MB) containing an encoded image. See
    [our docs](/assets/inputs#images) on image inputs for more information.
    """

    subject: Literal["object", "human"]

    tag: str


class GeminiImage3Pro(TypedDict, total=False):
    model: Required[Literal["gemini_image3_pro"]]

    prompt_text: Required[Annotated[str, PropertyInfo(alias="promptText")]]
    """This should describe in detail what should appear in the output."""

    ratio: Required[
        Literal[
            "1344:768",
            "768:1344",
            "1024:1024",
            "1184:864",
            "864:1184",
            "1536:672",
            "832:1248",
            "1248:832",
            "896:1152",
            "1152:896",
            "2048:2048",
            "1696:2528",
            "2528:1696",
            "1792:2400",
            "2400:1792",
            "1856:2304",
            "2304:1856",
            "1536:2752",
            "2752:1536",
            "3168:1344",
            "4096:4096",
            "3392:5056",
            "5056:3392",
            "3584:4800",
            "4800:3584",
            "3712:4608",
            "4608:3712",
            "3072:5504",
            "5504:3072",
            "6336:2688",
        ]
    ]
    """The resolution of the output image."""

    output_count: Annotated[Literal[1, 4], PropertyInfo(alias="outputCount")]
    """The number of images to generate.

    Increasing this number will affect the number of credits consumed by the
    generation. Up to four images can be generated at once.
    """

    reference_images: Annotated[Iterable[GeminiImage3ProReferenceImage], PropertyInfo(alias="referenceImages")]
    """
    An array of up to 14 images to be used as references for the generated image
    output. Up to five of those images can pass `subject: "human"` to maintain
    character consistency, and up to nine of those images can pass
    `subject: "object"` with high-fidelity images of objects to include in the
    output.
    """


class GeminiImage3ProReferenceImage(TypedDict, total=False):
    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:image/png;base64,...`, up to 5MB) containing an encoded image. See
    [our docs](/assets/inputs#images) on image inputs for more information.
    """

    subject: Literal["object", "human"]
    """
    Whether this is a reference of a human subject (for character consistency) or an
    object that appears in the output.
    """

    tag: str
    """A tag to identify the reference image.

    This is used to reference the image in prompt text. Must be 3-16 characters,
    start with a letter, and use only letters, digits, and underscores (no hyphens
    or other punctuation).
    """


class GptImage2_5Flare(TypedDict, total=False):
    model: Required[Literal["gpt_image_2_5_flare"]]

    prompt_text: Required[Annotated[str, PropertyInfo(alias="promptText")]]
    """A non-empty string describing the desired image."""

    ratio: Required[
        Literal[
            "2048:880",
            "1920:1088",
            "1920:1280",
            "1920:1440",
            "1920:1536",
            "1920:1920",
            "1536:1920",
            "1440:1920",
            "1280:1920",
            "1088:1920",
            "2912:1248",
            "2560:1440",
            "2560:1712",
            "2560:1920",
            "2560:2048",
            "2560:2560",
            "2048:2560",
            "1920:2560",
            "1712:2560",
            "1440:2560",
            "3840:1648",
            "3840:2160",
            "3504:2336",
            "3264:2448",
            "3200:2560",
            "2880:2880",
            "2560:3200",
            "2448:3264",
            "2336:3504",
            "2160:3840",
            "auto",
        ]
    ]
    """The resolution of the output image, expressed as `<width>:<height>`.

    Use `auto` to let the model choose.
    """

    background: Literal["opaque", "auto"]
    """Background treatment. Defaults to `auto`, which lets the model pick."""

    output_count: Annotated[int, PropertyInfo(alias="outputCount")]
    """The number of images to generate (1-10).

    Increasing this number will affect the number of credits consumed by the
    generation.
    """

    quality: Literal["low", "medium", "high", "xhigh", "max"]
    """Rendering quality. Higher qualities consume more credits. Defaults to `high`."""

    reference_images: Annotated[Iterable[GptImage2_5FlareReferenceImage], PropertyInfo(alias="referenceImages")]
    """
    An array of up to 16 images to be used as references for the generated image
    output. No two images may share the same tag. Each reference image adds 1 credit
    per generated image.
    """


class GptImage2_5FlareReferenceImage(TypedDict, total=False):
    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:image/png;base64,...`, up to 5MB) containing an encoded image. See
    [our docs](/assets/inputs#images) on image inputs for more information.
    """

    tag: str
    """An optional label for the reference image.

    Tags are not sent to the model and cannot be used to reference images in prompt
    text. Instead, refer to images by their order in this array (for example, "the
    first image" or "the second image"). Must be 3-16 characters, start with a
    letter, and use only letters, digits, and underscores (no hyphens or other
    punctuation).
    """


class GptImage2_5Sunburst(TypedDict, total=False):
    model: Required[Literal["gpt_image_2_5_sunburst"]]

    prompt_text: Required[Annotated[str, PropertyInfo(alias="promptText")]]
    """A non-empty string describing the desired image."""

    ratio: Required[
        Literal[
            "2048:880",
            "1920:1088",
            "1920:1280",
            "1920:1440",
            "1920:1536",
            "1920:1920",
            "1536:1920",
            "1440:1920",
            "1280:1920",
            "1088:1920",
            "2912:1248",
            "2560:1440",
            "2560:1712",
            "2560:1920",
            "2560:2048",
            "2560:2560",
            "2048:2560",
            "1920:2560",
            "1712:2560",
            "1440:2560",
            "3840:1648",
            "3840:2160",
            "3504:2336",
            "3264:2448",
            "3200:2560",
            "2880:2880",
            "2560:3200",
            "2448:3264",
            "2336:3504",
            "2160:3840",
            "auto",
        ]
    ]
    """The resolution of the output image, expressed as `<width>:<height>`.

    Use `auto` to let the model choose.
    """

    background: Literal["transparent", "opaque", "auto"]
    """Background treatment.

    Defaults to `auto`, which lets the model pick. Use `transparent` to generate a
    PNG with an alpha-channel background.
    """

    output_count: Annotated[int, PropertyInfo(alias="outputCount")]
    """The number of images to generate (1-10).

    Increasing this number will affect the number of credits consumed by the
    generation.
    """

    quality: Literal["low", "medium", "high", "xhigh", "max"]
    """Rendering quality. Higher qualities consume more credits. Defaults to `high`."""

    reference_images: Annotated[Iterable[GptImage2_5SunburstReferenceImage], PropertyInfo(alias="referenceImages")]
    """
    An array of up to 16 images to be used as references for the generated image
    output. No two images may share the same tag. Each reference image adds 1 credit
    per generated image.
    """


class GptImage2_5SunburstReferenceImage(TypedDict, total=False):
    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:image/png;base64,...`, up to 5MB) containing an encoded image. See
    [our docs](/assets/inputs#images) on image inputs for more information.
    """

    tag: str
    """An optional label for the reference image.

    Tags are not sent to the model and cannot be used to reference images in prompt
    text. Instead, refer to images by their order in this array (for example, "the
    first image" or "the second image"). Must be 3-16 characters, start with a
    letter, and use only letters, digits, and underscores (no hyphens or other
    punctuation).
    """


class BriaFibo1_5(TypedDict, total=False):
    model: Required[Literal["bria_fibo_1_5"]]

    prompt_text: Required[Annotated[str, PropertyInfo(alias="promptText")]]
    """A non-empty text prompt describing what should appear in the output image."""

    ratio: Required[
        Literal[
            "1024:1024",
            "768:1152",
            "1152:768",
            "768:1024",
            "1024:768",
            "768:960",
            "960:768",
            "576:1024",
            "1024:576",
            "2048:2048",
            "1536:2304",
            "2304:1536",
            "1536:2048",
            "2048:1536",
            "1536:1920",
            "1920:1536",
            "1152:2048",
            "2048:1152",
        ]
    ]
    """The resolution of the output image, expressed as `<width>:<height>`.

    1MP sizes cost 5 credits per image and 4MP sizes 10.
    """

    output_format: Annotated[Literal["png", "jpeg"], PropertyInfo(alias="outputFormat")]
    """The file format of the output image. Defaults to png."""

    reference_images: Annotated[Iterable[BriaFibo1_5ReferenceImage], PropertyInfo(alias="referenceImages")]
    """Up to 1 image to guide the generation.

    The prompt describes how the output should build on it.
    """

    seed: int
    """If unspecified, a random number is chosen.

    Using the same seed with an identical request reproduces the same image.
    """


class BriaFibo1_5ReferenceImage(TypedDict, total=False):
    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:image/png;base64,...`, up to 5MB) containing an encoded image. See
    [our docs](/assets/inputs#images) on image inputs for more information.
    """


class BriaFiboEdit1_5(TypedDict, total=False):
    model: Required[Literal["bria_fibo_edit_1_5"]]

    prompt_text: Required[Annotated[str, PropertyInfo(alias="promptText")]]
    """An instruction describing how to edit the reference images."""

    output_format: Annotated[Literal["png", "jpeg"], PropertyInfo(alias="outputFormat")]
    """The file format of the output image. Defaults to png."""

    ratio: Literal[
        "1024:1024",
        "768:1152",
        "1152:768",
        "768:1024",
        "1024:768",
        "768:960",
        "960:768",
        "576:1024",
        "1024:576",
        "auto",
    ]
    """The resolution of the output image, expressed as `<width>:<height>`.

    Omit it or use `auto` to keep the framing of the first reference image. Choosing
    a size requires at least 2 reference images; a single image always keeps its own
    framing.
    """

    reference_images: Annotated[Iterable[BriaFiboEdit1_5ReferenceImage], PropertyInfo(alias="referenceImages")]
    """1 to 4 images to edit.

    With several, the instruction describes how to combine them.
    """

    seed: int
    """If unspecified, a random number is chosen.

    Using the same seed with an identical request reproduces the same image.
    """


class BriaFiboEdit1_5ReferenceImage(TypedDict, total=False):
    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:image/png;base64,...`, up to 5MB) containing an encoded image. See
    [our docs](/assets/inputs#images) on image inputs for more information.
    """


class Ideogram4_0(TypedDict, total=False):
    model: Required[Literal["ideogram_4_0"]]

    prompt_text: Required[Annotated[str, PropertyInfo(alias="promptText")]]
    """Describe the image to generate, or how to remix the reference image."""

    output_count: Annotated[int, PropertyInfo(alias="outputCount")]
    """The number of images to generate.

    Increasing this number will affect the number of credits consumed by the
    generation.
    """

    quality: Literal["low", "medium", "high"]
    """How much rendering effort the model spends on each image.

    `low` costs 4 credits per image, `medium` 7 and `high` 11.
    """

    ratio: Literal[
        "2048:2048",
        "2560:1440",
        "1440:2560",
        "2304:1728",
        "1728:2304",
        "2496:1664",
        "1664:2496",
        "3072:1280",
        "1280:3072",
    ]
    """The resolution of the output image, expressed as `<width>:<height>`."""

    reference_images: Annotated[Iterable[Ideogram4_0ReferenceImage], PropertyInfo(alias="referenceImages")]
    """An image to remix. The prompt describes how the output should differ from it."""


class Ideogram4_0ReferenceImage(TypedDict, total=False):
    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:image/png;base64,...`, up to 5MB) containing an encoded image. See
    [our docs](/assets/inputs#images) on image inputs for more information.
    """


class Ideogram4_5(TypedDict, total=False):
    model: Required[Literal["ideogram_4_5"]]

    prompt_text: Required[Annotated[str, PropertyInfo(alias="promptText")]]
    """Describe the image to generate, or the changes to make to the reference images."""

    context_window: Annotated[str, PropertyInfo(alias="contextWindow")]
    """
    Precise-edit region: none, auto (requires maskUri), or top,left,bottom,right in
    original-image pixels, with exclusive maximum edges. A manual region preserves
    full resolution and all pixels outside it. All masked edit pixels must lie
    inside a manual region. Auto-fit may fall back to downscaling if the mask is too
    large. Requires edit-window access.
    """

    mask_uri: Annotated[str, PropertyInfo(alias="maskUri")]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:image/png;base64,...`, up to 5MB) containing an encoded image. See
    [our docs](/assets/inputs#images) on image inputs for more information.
    """

    output_count: Annotated[int, PropertyInfo(alias="outputCount")]
    """The number of images to generate.

    Increasing this number will affect the number of credits consumed by the
    generation.
    """

    precise_edit: Annotated[bool, PropertyInfo(alias="preciseEdit")]
    """When true, edit the first reference image.

    Requires at least one reference image. Whole-image edits above 4,194,304 pixels
    are scaled down. Set contextWindow to edit a region at full source resolution;
    auto-fit may still scale down if the mask cannot fit.
    """

    quality: Literal["very_low", "low", "medium", "high"]
    """How much rendering effort the model spends on each image.

    Defaults to `medium` (8 credits per image) when generating from reference images
    and `high` (25 credits) otherwise, including `preciseEdit`. `low` costs 4
    credits and `very_low` 1; `very_low` requires reference images and is not
    available with `preciseEdit`.
    """

    ratio: Literal[
        "1024:1024",
        "1280:720",
        "720:1280",
        "1152:864",
        "864:1152",
        "1248:832",
        "832:1248",
        "1120:896",
        "896:1120",
        "1440:720",
        "720:1440",
        "2048:2048",
        "2560:1440",
        "1440:2560",
        "2304:1728",
        "1728:2304",
        "2496:1664",
        "1664:2496",
        "2240:1792",
        "1792:2240",
        "2880:1440",
        "1440:2880",
        "1024:576",
        "576:1024",
        "1408:704",
        "704:1408",
        "auto",
    ]
    """The resolution of the output image, expressed as `<width>:<height>`.

    Omit it or use `auto` to let the model choose. With reference images, widescreen
    1K sizes are `1024:576`, `576:1024`, `1408:704`, `704:1408` instead of
    `1280:720`, `720:1280`, `1440:720`, `720:1440`. Not available with `maskUri` or
    `preciseEdit`, where the source and edit window determine output dimensions.
    """

    reference_images: Annotated[Iterable[Ideogram4_5ReferenceImage], PropertyInfo(alias="referenceImages")]
    """Up to 5 images to guide the generation.

    With `maskUri` or `preciseEdit`, the first image is the one being edited and the
    rest are references.
    """


class Ideogram4_5ReferenceImage(TypedDict, total=False):
    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:image/png;base64,...`, up to 5MB) containing an encoded image. See
    [our docs](/assets/inputs#images) on image inputs for more information.
    """


class Seedream5Flash(TypedDict, total=False):
    model: Required[Literal["seedream5_flash"]]

    prompt_text: Required[Annotated[str, PropertyInfo(alias="promptText")]]
    """A description of the image you want to generate."""

    ratio: Required[
        Literal[
            "1024:1024",
            "1184:896",
            "896:1184",
            "1376:768",
            "768:1376",
            "1248:832",
            "832:1248",
            "1568:672",
            "2048:2048",
            "2304:1728",
            "1728:2304",
            "2848:1600",
            "1600:2848",
            "2496:1664",
            "1664:2496",
            "3136:1344",
            "auto_1k",
            "auto_2k",
        ]
    ]
    """The resolution of the output image, expressed as `<width>:<height>`.

    Use `auto_1k` or `auto_2k` to let the model pick the aspect ratio at a fixed
    resolution tier.
    """

    output_count: Annotated[int, PropertyInfo(alias="outputCount")]
    """The number of images to generate.

    Increasing this number will affect the number of credits consumed by the
    generation.
    """

    output_format: Annotated[Literal["png", "jpeg"], PropertyInfo(alias="outputFormat")]
    """The file format of the output image. Defaults to png."""

    reference_images: Annotated[Iterable[Seedream5FlashReferenceImage], PropertyInfo(alias="referenceImages")]
    """Images to edit or combine.

    Refer to them in the prompt by upload order (Figure 1, Figure 2, and so on).
    """


class Seedream5FlashReferenceImage(TypedDict, total=False):
    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:image/png;base64,...`, up to 5MB) containing an encoded image. See
    [our docs](/assets/inputs#images) on image inputs for more information.
    """


class NanoBanana2_1(TypedDict, total=False):
    model: Required[Literal["nano_banana_2.1"]]

    prompt_text: Required[Annotated[str, PropertyInfo(alias="promptText")]]
    """A description of the image you want to generate."""

    ratio: Required[
        Literal[
            "1024:1024",
            "848:1264",
            "1264:848",
            "896:1200",
            "1200:896",
            "928:1152",
            "1152:928",
            "768:1376",
            "1376:768",
            "1584:672",
            "512:2064",
            "2064:512",
            "352:2928",
            "2928:352",
            "2048:2048",
            "1696:2528",
            "2528:1696",
            "1792:2400",
            "2400:1792",
            "1856:2304",
            "2304:1856",
            "1536:2752",
            "2752:1536",
            "3168:1344",
            "1024:4128",
            "4128:1024",
            "704:5856",
            "5856:704",
            "4096:4096",
            "3392:5056",
            "5056:3392",
            "3584:4800",
            "4800:3584",
            "3712:4608",
            "4608:3712",
            "3072:5504",
            "5504:3072",
            "6336:2688",
            "2048:8256",
            "8256:2048",
            "1408:11712",
            "11712:1408",
        ]
    ]
    """The resolution of the output image."""

    output_count: Annotated[int, PropertyInfo(alias="outputCount")]
    """The number of images to generate.

    Increasing this number will affect the number of credits consumed by the
    generation.
    """

    reference_images: Annotated[Iterable[NanoBanana2_1ReferenceImage], PropertyInfo(alias="referenceImages")]
    """Up to 14 images to edit, combine, or use as references for the output."""

    thinking_level: Annotated[Literal["minimal", "medium", "high"], PropertyInfo(alias="thinkingLevel")]
    """How much the model reasons about the prompt before generating.

    Defaults to medium.
    """


class NanoBanana2_1ReferenceImage(TypedDict, total=False):
    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:image/png;base64,...`, up to 5MB) containing an encoded image. See
    [our docs](/assets/inputs#images) on image inputs for more information.
    """

    tag: str
    """A tag to identify the reference image.

    This is used to reference the image in prompt text. Must be 3-16 characters,
    start with a letter, and use only letters, digits, and underscores.
    """


class RecraftV4_1Flash(TypedDict, total=False):
    model: Required[Literal["recraft_v4_1_flash"]]

    prompt_text: Required[Annotated[str, PropertyInfo(alias="promptText")]]
    """A description of the image you want to generate."""

    ratio: Required[
        Literal[
            "1024:1024",
            "1536:768",
            "768:1536",
            "1280:832",
            "832:1280",
            "1216:896",
            "896:1216",
            "1152:896",
            "896:1152",
            "832:1344",
            "1280:896",
            "896:1280",
            "1344:768",
            "768:1344",
        ]
    ]
    """The output dimensions, expressed as `<width>:<height>`."""

    background_color: Annotated[str, PropertyInfo(alias="backgroundColor")]
    """A preferred background color as a six-digit hex string."""

    colors: SequenceNotStr[str]
    """Preferred colors as six-digit hex strings."""

    output_count: Annotated[int, PropertyInfo(alias="outputCount")]
    """The number of images to generate. Each image is billed separately."""

    output_format: Annotated[Literal["webp", "png"], PropertyInfo(alias="outputFormat")]
    """The output file format. Defaults to webp."""

    seed: int


class RecraftV4_1Vector(TypedDict, total=False):
    model: Required[Literal["recraft_v4_1_vector"]]

    prompt_text: Required[Annotated[str, PropertyInfo(alias="promptText")]]
    """Describe the vector illustration you want to generate."""

    background_color: Annotated[str, PropertyInfo(alias="backgroundColor")]
    """The preferred background color as a six-digit hex value.

    This is a generation hint, not an exact color constraint; the generated
    background may use a different shade.
    """

    colors: SequenceNotStr[str]
    """Preferred colors as six-digit hex values, such as #FF8800."""

    ratio: Literal["1024:1024", "1216:896", "896:1216", "1344:768", "768:1344"]
    """The width and height declared by the output SVG.

    Vector artwork can be scaled after generation.
    """


class IdeogramVector(TypedDict, total=False):
    model: Required[Literal["ideogram_vector"]]

    prompt_text: Required[Annotated[str, PropertyInfo(alias="promptText")]]
    """Describe the vector illustration you want to generate."""

    quality: Literal["low", "medium", "high"]
    """Rendering quality. Higher quality costs more credits."""

    ratio: Literal["auto"]
    """Let the model choose the framing of the SVG."""

    reference_images: Annotated[Iterable[IdeogramVectorReferenceImage], PropertyInfo(alias="referenceImages")]
    """Images to guide the illustration.

    To trace a source image, use image_to_vector instead.
    """

    seed: int


class IdeogramVectorReferenceImage(TypedDict, total=False):
    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:image/png;base64,...`, up to 5MB) containing an encoded image. See
    [our docs](/assets/inputs#images) on image inputs for more information.
    """


class GptImage2_6Sunburst(TypedDict, total=False):
    model: Required[Literal["gpt_image_2_6_sunburst"]]

    prompt_text: Required[Annotated[str, PropertyInfo(alias="promptText")]]
    """A non-empty string describing the desired image."""

    ratio: Required[
        Literal[
            "2048:880",
            "1920:1088",
            "1920:1280",
            "1920:1440",
            "1920:1536",
            "1920:1920",
            "1536:1920",
            "1440:1920",
            "1280:1920",
            "1088:1920",
            "2912:1248",
            "2560:1440",
            "2560:1712",
            "2560:1920",
            "2560:2048",
            "2560:2560",
            "2048:2560",
            "1920:2560",
            "1712:2560",
            "1440:2560",
            "3840:1648",
            "3840:2160",
            "3504:2336",
            "3264:2448",
            "3200:2560",
            "2880:2880",
            "2560:3200",
            "2448:3264",
            "2336:3504",
            "2160:3840",
            "auto",
        ]
    ]
    """The resolution of the output image, expressed as `<width>:<height>`.

    Use `auto` to let the model choose.
    """

    background: Literal["transparent", "opaque", "auto"]
    """Background treatment.

    Defaults to `auto`, which lets the model pick. Use `transparent` for an
    alpha-channel background, which `jpeg` output does not support.
    """

    frame_count: Annotated[int, PropertyInfo(alias="frameCount")]
    """Number of animation frames. Only supported for GIF output."""

    frame_duration_ms: Annotated[int, PropertyInfo(alias="frameDurationMs")]
    """Duration of each animation frame in milliseconds.

    Only supported for GIF output.
    """

    output_count: Annotated[int, PropertyInfo(alias="outputCount")]
    """The number of images to generate (1-10).

    Increasing this number will affect the number of credits consumed by the
    generation.
    """

    output_format: Annotated[Literal["png", "jpeg", "webp", "gif", "svg"], PropertyInfo(alias="outputFormat")]
    """Output format.

    Defaults to PNG. JPEG and WebP produce smaller files; JPEG cannot have a
    transparent background. GIF and SVG cannot use reference images; GIF requires
    ratio auto.
    """

    quality: Literal["low", "medium", "high"]
    """Rendering quality. Higher qualities consume more credits. Defaults to `high`."""

    reasoning_effort: Annotated[Literal["low", "medium", "high"], PropertyInfo(alias="reasoningEffort")]
    """How much reasoning to use before rendering. Defaults to `high`."""

    reference_images: Annotated[Iterable[GptImage2_6SunburstReferenceImage], PropertyInfo(alias="referenceImages")]
    """
    An array of up to 16 images to be used as references for the generated image
    output. No two images may share the same tag. Each reference image adds 1 credit
    per generated image.
    """


class GptImage2_6SunburstReferenceImage(TypedDict, total=False):
    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:image/png;base64,...`, up to 5MB) containing an encoded image. See
    [our docs](/assets/inputs#images) on image inputs for more information.
    """

    tag: str
    """An optional label for the reference image.

    Tags are not sent to the model and cannot be used to reference images in prompt
    text. Instead, refer to images by their order in this array (for example, "the
    first image" or "the second image"). Must be 3-16 characters, start with a
    letter, and use only letters, digits, and underscores (no hyphens or other
    punctuation).
    """


class GptImage2_6Flare(TypedDict, total=False):
    model: Required[Literal["gpt_image_2_6_flare"]]

    prompt_text: Required[Annotated[str, PropertyInfo(alias="promptText")]]
    """A non-empty string describing the desired image."""

    ratio: Required[
        Literal[
            "2048:880",
            "1920:1088",
            "1920:1280",
            "1920:1440",
            "1920:1536",
            "1920:1920",
            "1536:1920",
            "1440:1920",
            "1280:1920",
            "1088:1920",
            "2912:1248",
            "2560:1440",
            "2560:1712",
            "2560:1920",
            "2560:2048",
            "2560:2560",
            "2048:2560",
            "1920:2560",
            "1712:2560",
            "1440:2560",
            "3840:1648",
            "3840:2160",
            "3504:2336",
            "3264:2448",
            "3200:2560",
            "2880:2880",
            "2560:3200",
            "2448:3264",
            "2336:3504",
            "2160:3840",
            "auto",
        ]
    ]
    """The resolution of the output image, expressed as `<width>:<height>`.

    Use `auto` to let the model choose.
    """

    background: Literal["transparent", "opaque", "auto"]
    """Background treatment.

    Defaults to `auto`, which lets the model pick. Use `transparent` for an
    alpha-channel background, which `jpeg` output does not support.
    """

    frame_count: Annotated[int, PropertyInfo(alias="frameCount")]
    """Number of animation frames. Only supported for GIF output."""

    frame_duration_ms: Annotated[int, PropertyInfo(alias="frameDurationMs")]
    """Duration of each animation frame in milliseconds.

    Only supported for GIF output.
    """

    output_count: Annotated[int, PropertyInfo(alias="outputCount")]
    """The number of images to generate (1-10).

    Increasing this number will affect the number of credits consumed by the
    generation.
    """

    output_format: Annotated[Literal["png", "jpeg", "webp", "gif", "svg"], PropertyInfo(alias="outputFormat")]
    """Output format.

    Defaults to PNG. JPEG and WebP produce smaller files; JPEG cannot have a
    transparent background. GIF and SVG cannot use reference images; GIF requires
    ratio auto.
    """

    quality: Literal["low", "medium", "high"]
    """Rendering quality. Higher qualities consume more credits. Defaults to `high`."""

    reasoning_effort: Annotated[Literal["low", "medium", "high"], PropertyInfo(alias="reasoningEffort")]
    """How much reasoning to use before rendering. Defaults to `high`."""

    reference_images: Annotated[Iterable[GptImage2_6FlareReferenceImage], PropertyInfo(alias="referenceImages")]
    """
    An array of up to 16 images to be used as references for the generated image
    output. No two images may share the same tag. Each reference image adds 1 credit
    per generated image.
    """


class GptImage2_6FlareReferenceImage(TypedDict, total=False):
    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:image/png;base64,...`, up to 5MB) containing an encoded image. See
    [our docs](/assets/inputs#images) on image inputs for more information.
    """

    tag: str
    """An optional label for the reference image.

    Tags are not sent to the model and cannot be used to reference images in prompt
    text. Instead, refer to images by their order in this array (for example, "the
    first image" or "the second image"). Must be 3-16 characters, start with a
    letter, and use only letters, digits, and underscores (no hyphens or other
    punctuation).
    """


class Seedream5ProLayers(TypedDict, total=False):
    model: Required[Literal["seedream5_pro_layers"]]

    reference_images: Required[
        Annotated[Iterable[Seedream5ProLayersReferenceImage], PropertyInfo(alias="referenceImages")]
    ]
    """The image to split into editable layers.

    Layer ordering and positioning are returned in the completed task’s layers
    field.
    """

    optimize_prompt_mode: Annotated[Literal["standard", "fast"], PropertyInfo(alias="optimizePromptMode")]
    """Prompt optimization: standard prioritizes quality; fast reduces generation time.

    Defaults to standard.
    """

    output_format: Annotated[Literal["png", "jpeg"], PropertyInfo(alias="outputFormat")]
    """Base image format; defaults to png.

    Separated layers always use PNG with transparency.
    """

    prompt_text: Annotated[str, PropertyInfo(alias="promptText")]
    """Optional instructions describing which elements to separate.

    Omit to split the image automatically.
    """

    resolution: Literal["auto", "1k", "1.5k", "2k"]
    """Output resolution tier.

    Defaults to auto, which adapts to the input image. The base image and layers
    preserve their respective aspect ratios.
    """


class Seedream5ProLayersReferenceImage(TypedDict, total=False):
    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:image/png;base64,...`, up to 5MB) containing an encoded image. See
    [our docs](/assets/inputs#images) on image inputs for more information.
    """


class Seedream5_5(TypedDict, total=False):
    model: Required[Literal["seedream5.5"]]

    prompt_text: Required[Annotated[str, PropertyInfo(alias="promptText")]]
    """A description of the image you want to generate."""

    ratio: Required[
        Literal[
            "1024:1024",
            "1152:864",
            "864:1152",
            "1424:800",
            "800:1424",
            "1248:832",
            "832:1248",
            "1568:672",
            "1536:1536",
            "1792:1344",
            "1344:1792",
            "2048:1152",
            "1152:2048",
            "1872:1248",
            "1248:1872",
            "2352:1008",
            "2048:2048",
            "2368:1776",
            "1776:2368",
            "2816:1584",
            "1584:2816",
            "2496:1664",
            "1664:2496",
            "3136:1344",
            "2880:2880",
            "3264:2448",
            "2448:3264",
            "3840:2160",
            "2160:3840",
            "3504:2336",
            "2336:3504",
            "4368:1872",
            "auto_1k",
            "auto_1.5k",
            "auto_2k",
            "auto_4k",
        ]
    ]
    """The resolution of the output image, expressed as `<width>:<height>`.

    Use `auto_1k`, `auto_1.5k`, `auto_2k` or `auto_4k` to let the model pick the
    aspect ratio at a fixed resolution tier. With `auto_4k`, the output takes the 4K
    aspect ratio nearest to the first reference image, or 1:1 without reference
    images.
    """

    background: Literal["transparent", "opaque"]
    """Whether the image has a transparent or an opaque background.

    A transparent background needs the png output format. Omit to let the model
    decide from the prompt.
    """

    output_count: Annotated[int, PropertyInfo(alias="outputCount")]
    """The number of images to generate.

    Increasing this number will affect the number of credits consumed by the
    generation.
    """

    output_format: Annotated[Literal["png", "jpeg"], PropertyInfo(alias="outputFormat")]
    """The file format of the output image. Defaults to png."""

    reference_images: Annotated[Iterable[Seedream5_5ReferenceImage], PropertyInfo(alias="referenceImages")]
    """Images to edit or combine.

    Refer to them in the prompt by upload order (Figure 1, Figure 2, and so on).
    """


class Seedream5_5ReferenceImage(TypedDict, total=False):
    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:image/png;base64,...`, up to 5MB) containing an encoded image. See
    [our docs](/assets/inputs#images) on image inputs for more information.
    """


class Seedream5_5Layers(TypedDict, total=False):
    model: Required[Literal["seedream5.5_layers"]]

    reference_images: Required[
        Annotated[Iterable[Seedream5_5LayersReferenceImage], PropertyInfo(alias="referenceImages")]
    ]
    """The image to split into editable layers.

    Layer ordering and positioning are returned in the completed task’s layers
    field.
    """

    max_images: Annotated[int, PropertyInfo(alias="maxImages")]
    """The most images the task may return, counting the base image.

    Each returned image is billed separately. Defaults to 30.
    """

    output_format: Annotated[Literal["png", "jpeg"], PropertyInfo(alias="outputFormat")]
    """Base image format; defaults to png.

    Separated layers always use PNG with transparency.
    """

    prompt_text: Annotated[str, PropertyInfo(alias="promptText")]
    """Optional instructions describing which elements to separate.

    Omit to split the image automatically.
    """

    resolution: Literal["auto", "1k", "1.5k", "2k"]
    """Output resolution tier.

    Defaults to auto, which adapts to the input image. The base image and layers
    preserve their respective aspect ratios.
    """


class Seedream5_5LayersReferenceImage(TypedDict, total=False):
    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:image/png;base64,...`, up to 5MB) containing an encoded image. See
    [our docs](/assets/inputs#images) on image inputs for more information.
    """


class MinimaxH3Image(TypedDict, total=False):
    model: Required[Literal["minimax_h3_image"]]

    prompt_text: Required[Annotated[str, PropertyInfo(alias="promptText")]]
    """A non-empty text prompt describing what should appear in the output image."""

    ratio: Required[
        Literal[
            "1024:1024",
            "1152:928",
            "928:1152",
            "1184:896",
            "896:1184",
            "1248:832",
            "832:1248",
            "1376:768",
            "768:1376",
            "1440:736",
            "736:1440",
            "1568:672",
            "672:1568",
            "1760:576",
            "576:1760",
            "2048:2048",
            "2304:1824",
            "1824:2304",
            "2368:1760",
            "1760:2368",
            "2496:1664",
            "1664:2496",
            "2720:1536",
            "1536:2720",
            "2912:1440",
            "1440:2912",
            "3136:1344",
            "1344:3136",
            "3552:1184",
            "1184:3552",
            "4096:4096",
            "4576:3648",
            "3648:4576",
            "4736:3552",
            "3552:4736",
            "5024:3360",
            "3360:5024",
            "5472:3072",
            "3072:5472",
            "5792:2912",
            "2912:5792",
            "6272:2688",
            "2688:6272",
            "7104:2368",
            "2368:7104",
            "auto_1k",
            "auto_2k",
            "auto_4k",
        ]
    ]
    """The resolution of the output image, expressed as `<width>:<height>`.

    4K ratios cost more credits per image than 1K and 2K. Use `auto_1k`, `auto_2k`
    or `auto_4k` to pick a resolution tier and let the model choose the framing from
    the prompt.
    """

    highspeed: bool
    """
    When true, generate with the faster MiniMax H3 Image Highspeed model, which
    costs more credits per image. Defaults to false.
    """

    output_count: Annotated[int, PropertyInfo(alias="outputCount")]
    """The number of images to generate.

    Increasing this number will affect the number of credits consumed by the
    generation.
    """

    reference_images: Annotated[Iterable[MinimaxH3ImageReferenceImage], PropertyInfo(alias="referenceImages")]
    """Up to 16 images to edit or combine.

    Refer to them in the prompt by upload order (image 1, image 2, and so on). Each
    reference image adds to the credits per image.
    """


class MinimaxH3ImageReferenceImage(TypedDict, total=False):
    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:image/png;base64,...`, up to 5MB) containing an encoded image. See
    [our docs](/assets/inputs#images) on image inputs for more information.
    """


class Gemini2_5Flash(TypedDict, total=False):
    model: Required[Literal["gemini_2.5_flash"]]

    prompt_text: Required[Annotated[str, PropertyInfo(alias="promptText")]]
    """This should describe in detail what should appear in the output."""

    ratio: Required[
        Literal[
            "1344:768",
            "768:1344",
            "1024:1024",
            "1184:864",
            "864:1184",
            "1536:672",
            "832:1248",
            "1248:832",
            "896:1152",
            "1152:896",
        ]
    ]
    """The resolution of the output image."""

    reference_images: Annotated[Iterable[Gemini2_5FlashReferenceImage], PropertyInfo(alias="referenceImages")]
    """
    An array of up to three images to be used as references for the generated image
    output.
    """


class Gemini2_5FlashReferenceImage(TypedDict, total=False):
    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:image/png;base64,...`, up to 5MB) containing an encoded image. See
    [our docs](/assets/inputs#images) on image inputs for more information.
    """

    tag: str
    """A tag to identify the reference image.

    This is used to reference the image in prompt text. Must be 3-16 characters,
    start with a letter, and use only letters, digits, and underscores (no hyphens
    or other punctuation).
    """


class Ideogram4_6(TypedDict, total=False):
    model: Required[Literal["ideogram_4_6"]]

    prompt_text: Required[Annotated[str, PropertyInfo(alias="promptText")]]
    """
    Describe the image to generate, or the changes to make to the first reference
    image.
    """

    background: Literal["transparent", "opaque"]
    """
    Use `transparent` to return a PNG with an alpha channel, or `opaque` for a solid
    background. Omit it to let the model decide. Not available with `maskUri` or
    `preciseEdit`.
    """

    context_window: Annotated[str, PropertyInfo(alias="contextWindow")]
    """
    Precise-edit region: `none`, `auto` (requires `maskUri`), or
    `top,left,bottom,right` in original-image pixels, with exclusive maximum edges.
    A manual region preserves full resolution and all pixels outside it. All masked
    edit pixels must lie inside a manual region. Requires edit-window access.
    """

    magic_prompt: Annotated[Literal["auto", "on", "off"], PropertyInfo(alias="magicPrompt")]
    """Whether Ideogram rewrites the prompt to add detail before generating.

    Defaults to `auto`. Only `auto` is available with reference images.
    """

    mask_uri: Annotated[str, PropertyInfo(alias="maskUri")]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:image/png;base64,...`, up to 5MB) containing an encoded image. See
    [our docs](/assets/inputs#images) on image inputs for more information.
    """

    output_count: Annotated[int, PropertyInfo(alias="outputCount")]
    """The number of images to generate.

    Increasing this number will affect the number of credits consumed by the
    generation.
    """

    precise_edit: Annotated[bool, PropertyInfo(alias="preciseEdit")]
    """When true, change part of the first reference image and keep its size.

    Requires at least one reference image, which may be up to 64 megapixels.
    Whole-image edits above 4,194,304 pixels are scaled down. Set `contextWindow` to
    edit a region at full source resolution.
    """

    quality: Literal["very_low", "low", "medium", "high"]
    """How much rendering effort the model spends on each image.

    Defaults to `medium`. Credits per image at 2K / 4K: `very_low` 1 (2K only),
    `low` 3 / 6, `medium` 6 / 12, `high` 10 / 20. With reference images or
    `preciseEdit`: `medium` 6 / 20, `high` 22 / 60. Edits that keep the source size
    are billed at 4K when the source is larger than 2048×2048 pixels.
    """

    ratio: Literal[
        "auto",
        "2048:2048",
        "2560:1440",
        "1440:2560",
        "2304:1728",
        "1728:2304",
        "2496:1664",
        "1664:2496",
        "2240:1792",
        "1792:2240",
        "2880:1440",
        "1440:2880",
        "4096:4096",
        "4096:2304",
        "2304:4096",
        "4096:3072",
        "3072:4096",
        "3840:2560",
        "2560:3840",
        "3840:3072",
        "3072:3840",
        "4096:2048",
        "2048:4096",
    ]
    """The resolution of the output image, expressed as `<width>:<height>`.

    Omit it or use `auto` to let the model choose a size around 2K. `4096:4096`,
    `4096:2304`, `2304:4096`, `4096:3072`, `3072:4096`, `3840:2560`, `2560:3840`,
    `3840:3072`, `3072:3840`, `4096:2048`, `2048:4096` are 4K and billed at the 4K
    price. Not available with `maskUri` or `preciseEdit`, which keep the size of the
    first reference image.
    """

    reference_images: Annotated[Iterable[Ideogram4_6ReferenceImage], PropertyInfo(alias="referenceImages")]
    """Up to 5 images.

    The first image is the one being edited and the rest are references.
    """

    seed: int
    """A fixed seed reproduces the same result for the same request.

    Omit it for a random seed.
    """


class Ideogram4_6ReferenceImage(TypedDict, total=False):
    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:image/png;base64,...`, up to 5MB) containing an encoded image. See
    [our docs](/assets/inputs#images) on image inputs for more information.
    """


TextToImageCreateParams: TypeAlias = Union[
    Gen4ImageTurbo,
    Gen4Image,
    GptImage2,
    GeminiImage3_1Flash,
    MuseImage,
    Seedream5Pro,
    Seedream5Lite,
    GrokImagineImage2,
    GeminiImage3_1FlashLite,
    GeminiImage3Pro,
    GptImage2_5Flare,
    GptImage2_5Sunburst,
    BriaFibo1_5,
    BriaFiboEdit1_5,
    Ideogram4_0,
    Ideogram4_5,
    Seedream5Flash,
    NanoBanana2_1,
    RecraftV4_1Flash,
    RecraftV4_1Vector,
    IdeogramVector,
    GptImage2_6Sunburst,
    GptImage2_6Flare,
    Seedream5ProLayers,
    Seedream5_5,
    Seedream5_5Layers,
    MinimaxH3Image,
    Gemini2_5Flash,
    Ideogram4_6,
]
