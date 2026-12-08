# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

import datetime
from typing import List, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = [
    "OrganizationRetrieveUsageResponse",
    "Result",
    "ResultUsedCredit",
    "ResultsByAPIKey",
    "ResultsByAPIKeyUsedCredit",
    "ResultsByTag",
    "ResultsByTagUsedCredit",
]


class ResultUsedCredit(BaseModel):
    amount: int
    """The net number of credits spent on the model.

    May be negative if refunds exceeded charges on this day.
    """

    model: Literal[
        "trellis_2",
        "hunyuan_3d_3_1_pro",
        "tripo3d_h3_1",
        "gen4.5",
        "gen3a_turbo",
        "gen4_turbo",
        "ideogram_vector",
        "recraft_v4_1_vector",
        "gen4_image",
        "gen4_image_turbo",
        "gpt_image_2",
        "gpt_image_2_5_flare",
        "gpt_image_2_5_sunburst",
        "gpt_image_2_6_flare",
        "gpt_image_2_6_sunburst",
        "act_two",
        "gen4_aleph",
        "veo3",
        "veo3.1",
        "veo3.1_fast",
        "gemini_2.5_flash",
        "gemini_image3_pro",
        "gemini_image3.1_flash",
        "gemini_image3.1_flash_lite",
        "nano_banana_2.1",
        "recraft_v4_1_flash",
        "seedream5_pro_layers",
        "seedream5_pro",
        "seedream5_flash",
        "seedream5.5",
        "seedream5.5_layers",
        "seedream5_lite",
        "gemini_omni_flash",
        "gemini_omni_flash_1.2",
        "gemini_omni_flash_1.1",
        "eleven_multilingual_v2",
        "seed_audio",
        "seed_audio_1_5",
        "eleven_v3",
        "eleven_v4",
        "eleven_v4_turbo",
        "gemini_3.8_flash_tts",
        "gemini_3.8_flash_lite_tts",
        "eleven_text_to_sound_v2",
        "mirelo_sfx_2_0",
        "eleven_music_v2_5",
        "eleven_voice_isolation",
        "eleven_voice_dubbing",
        "eleven_multilingual_sts_v2",
        "gwm1_avatars",
        "gwm1_avatar_async_audio_to_video",
        "gwm1_avatar_async_text_to_video",
        "voice_processing",
        "seedance2",
        "seedance2_5",
        "seedance2_5_flash",
        "seedance2_fast",
        "seedance2_mini",
        "hailuo3",
        "hailuo3_highspeed",
        "hailuo3_lite",
        "h3_max",
        "wan3",
        "wan3_prime",
        "happywan",
        "happywan_prime",
        "grok_imagine_1_5",
        "grok_imagine_1_5_lite",
        "grok_imagine_image_2",
        "muse_image",
        "minimax_h3_image",
        "bria_fibo_1_5",
        "bria_fibo_edit_1_5",
        "ideogram_4_0",
        "ideogram_4_5",
        "ideogram_4_6",
        "magnific_precision_upscaler_v2",
        "magnific_video_upscaler_creative",
        "ruby",
        "enhance_frame_rate",
        "kling2.5_turbo_pro",
        "kling_4_flash",
        "kling_4",
        "kling3.0_pro",
        "kling3.0_4k",
        "kling3.0_standard",
        "klingO3_pro",
        "klingO3_standard",
        "klingO3_4k",
        "happyhorse_1_0",
        "aleph2",
        "product_swap",
        "product_ad",
        "multi_shot_video",
        "product_ugc",
        "marketing_stock_image",
        "product_campaign_image",
        "ad_localization",
    ]
    """The model that credits were spent on."""


class Result(BaseModel):
    date: datetime.date
    """The date of the usage data in ISO-8601 format (YYYY-MM-DD).

    All dates are in UTC.
    """

    used_credits: List[ResultUsedCredit] = FieldInfo(alias="usedCredits")
    """The credits used per model for the given date."""


class ResultsByAPIKeyUsedCredit(BaseModel):
    amount: int

    api_key_id: str = FieldInfo(alias="apiKeyId")


class ResultsByAPIKey(BaseModel):
    date: datetime.date

    used_credits: List[ResultsByAPIKeyUsedCredit] = FieldInfo(alias="usedCredits")


class ResultsByTagUsedCredit(BaseModel):
    amount: int
    """The net number of credits spent under the tag.

    May be negative if refunds exceeded charges on this day.
    """

    tag: Optional[str] = None
    """
    The tag that credits were spent under, or null for usage without a matching tag.
    """


class ResultsByTag(BaseModel):
    date: datetime.date
    """The date of the usage data in ISO-8601 format (YYYY-MM-DD).

    All dates are in UTC.
    """

    used_credits: List[ResultsByTagUsedCredit] = FieldInfo(alias="usedCredits")
    """The credits used per tag for the date."""


class OrganizationRetrieveUsageResponse(BaseModel):
    models: List[
        Literal[
            "trellis_2",
            "hunyuan_3d_3_1_pro",
            "tripo3d_h3_1",
            "gen4.5",
            "gen3a_turbo",
            "gen4_turbo",
            "ideogram_vector",
            "recraft_v4_1_vector",
            "gen4_image",
            "gen4_image_turbo",
            "gpt_image_2",
            "gpt_image_2_5_flare",
            "gpt_image_2_5_sunburst",
            "gpt_image_2_6_flare",
            "gpt_image_2_6_sunburst",
            "act_two",
            "gen4_aleph",
            "veo3",
            "veo3.1",
            "veo3.1_fast",
            "gemini_2.5_flash",
            "gemini_image3_pro",
            "gemini_image3.1_flash",
            "gemini_image3.1_flash_lite",
            "nano_banana_2.1",
            "recraft_v4_1_flash",
            "seedream5_pro_layers",
            "seedream5_pro",
            "seedream5_flash",
            "seedream5.5",
            "seedream5.5_layers",
            "seedream5_lite",
            "gemini_omni_flash",
            "gemini_omni_flash_1.2",
            "gemini_omni_flash_1.1",
            "eleven_multilingual_v2",
            "seed_audio",
            "seed_audio_1_5",
            "eleven_v3",
            "eleven_v4",
            "eleven_v4_turbo",
            "gemini_3.8_flash_tts",
            "gemini_3.8_flash_lite_tts",
            "eleven_text_to_sound_v2",
            "mirelo_sfx_2_0",
            "eleven_music_v2_5",
            "eleven_voice_isolation",
            "eleven_voice_dubbing",
            "eleven_multilingual_sts_v2",
            "gwm1_avatars",
            "gwm1_avatar_async_audio_to_video",
            "gwm1_avatar_async_text_to_video",
            "voice_processing",
            "seedance2",
            "seedance2_5",
            "seedance2_5_flash",
            "seedance2_fast",
            "seedance2_mini",
            "hailuo3",
            "hailuo3_highspeed",
            "hailuo3_lite",
            "h3_max",
            "wan3",
            "wan3_prime",
            "happywan",
            "happywan_prime",
            "grok_imagine_1_5",
            "grok_imagine_1_5_lite",
            "grok_imagine_image_2",
            "muse_image",
            "minimax_h3_image",
            "bria_fibo_1_5",
            "bria_fibo_edit_1_5",
            "ideogram_4_0",
            "ideogram_4_5",
            "ideogram_4_6",
            "magnific_precision_upscaler_v2",
            "magnific_video_upscaler_creative",
            "ruby",
            "enhance_frame_rate",
            "kling2.5_turbo_pro",
            "kling_4_flash",
            "kling_4",
            "kling3.0_pro",
            "kling3.0_4k",
            "kling3.0_standard",
            "klingO3_pro",
            "klingO3_standard",
            "klingO3_4k",
            "happyhorse_1_0",
            "aleph2",
            "product_swap",
            "product_ad",
            "multi_shot_video",
            "product_ugc",
            "marketing_stock_image",
            "product_campaign_image",
            "ad_localization",
        ]
    ]
    """The list of models with usage during the queried time range."""

    results: List[Result]

    api_keys: Optional[List[str]] = FieldInfo(alias="apiKeys", default=None)
    """Reserved for future use."""

    results_by_api_key: Optional[List[ResultsByAPIKey]] = FieldInfo(alias="resultsByApiKey", default=None)
    """Reserved for future use."""

    results_by_tag: Optional[List[ResultsByTag]] = FieldInfo(alias="resultsByTag", default=None)
    """Credit usage broken down by tag, present when `groupBy` is set.

    With `groupBy: "tag"`, a generation with several tags counts toward each of
    them, so the buckets can add up to more than the total. With
    `groupBy: "tag:<key>"`, each generation counts once, under its `<key>:<value>`
    tag.
    """

    tags: Optional[List[str]] = None
    """
    The tags on usage in the queried time range, sorted alphabetically, present when
    `tags` or `groupBy` is set. Lists at most the 1,000 tags with the most credits.
    """
