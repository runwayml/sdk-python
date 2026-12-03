# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union, Iterable
from typing_extensions import Literal, Required, Annotated, TypeAlias, TypedDict

from .._types import SequenceNotStr
from .._utils import PropertyInfo

__all__ = [
    "TextToSpeechCreateParams",
    "SeedAudio",
    "SeedAudioVoice",
    "ElevenV4",
    "ElevenV4Voice",
    "ElevenV4VoiceRunwayPreset",
    "ElevenV4VoiceCustom",
    "Gemini3_8FlashTts",
    "Gemini3_8FlashTtsTurn",
    "Gemini3_8FlashLiteTts",
    "Gemini3_8FlashLiteTtsTurn",
    "ElevenMultilingualV2",
    "ElevenMultilingualV2Voice",
    "ElevenMultilingualV2VoiceRunwayPreset",
    "ElevenMultilingualV2VoiceCustom",
    "ElevenV3",
    "ElevenV3Voice",
    "ElevenV3VoiceRunwayPreset",
    "ElevenV3VoiceCustom",
    "ElevenV4Turbo",
    "ElevenV4TurboVoice",
    "ElevenV4TurboVoiceRunwayPreset",
    "ElevenV4TurboVoiceCustom",
]


class SeedAudio(TypedDict, total=False):
    model: Required[Literal["seed_audio"]]

    prompt_text: Required[Annotated[str, PropertyInfo(alias="promptText")]]
    """A non-empty text prompt.

    For text-to-speech, the words to speak. For text-to-audio, a scene description
    that can include voice direction, dialogue, music, and sound effects.
    """

    loudness_rate: Annotated[int, PropertyInfo(alias="loudnessRate")]
    """Relative output loudness. Negative is quieter, positive is louder; 0 is normal."""

    output_format: Annotated[Literal["wav", "mp3", "ogg_opus"], PropertyInfo(alias="outputFormat")]
    """Output audio container/format."""

    pitch_rate: Annotated[int, PropertyInfo(alias="pitchRate")]
    """Pitch shift in semitones. Negative lowers, positive raises; 0 is unchanged."""

    sample_rate: Annotated[Literal[8000, 16000, 24000, 32000, 44100, 48000], PropertyInfo(alias="sampleRate")]
    """Output sample rate in Hz."""

    speech_rate: Annotated[int, PropertyInfo(alias="speechRate")]
    """Relative speech speed. Negative is slower, positive is faster; 0 is normal."""

    voice: SeedAudioVoice
    """The voice to use for text-to-speech generation.

    If omitted, a default voice is used.
    """


class SeedAudioVoice(TypedDict, total=False):
    """The voice to use for text-to-speech generation.

    If omitted, a default voice is used.
    """

    audio_uri: Required[Annotated[str, PropertyInfo(alias="audioUri")]]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:audio/mp3;base64,...`, up to 5MB) containing an encoded audio. See
    [our docs](/assets/inputs#audio) on audio inputs for more information.
    """

    type: Required[Literal["reference-audio"]]


class ElevenV4(TypedDict, total=False):
    model: Required[Literal["eleven_v4"]]

    prompt_text: Required[Annotated[str, PropertyInfo(alias="promptText")]]
    """The text to convert to speech.

    You can include expressive audio tags like [laughs], [whispers], or [pause] in
    the script.
    """

    voice: Required[ElevenV4Voice]
    """The voice to use for the generated speech."""

    language_code: Annotated[str, PropertyInfo(alias="languageCode")]
    """Language code to enforce pronunciation, such as "en" or "pt".

    A regional code such as "pt-BR" is read as its language.
    """

    next_text: Annotated[str, PropertyInfo(alias="nextText")]
    """
    Text that comes after this request, so the speech can lead into a later
    generation.
    """

    previous_text: Annotated[str, PropertyInfo(alias="previousText")]
    """
    Text that comes before this request, so the speech can continue from an earlier
    generation.
    """

    seed: int
    """Optional seed for more consistent output.

    The same seed and settings tend to sound alike, but it is not guaranteed.
    """

    similarity_boost: Annotated[float, PropertyInfo(alias="similarityBoost")]
    """How closely the output tracks the original speaker."""

    speed: float
    """Speech speed multiplier.

    Values below 1 slow the speech down, and values above 1 speed it up.
    """

    stability: float
    """Voice stability.

    Lower values allow broader emotional range; higher values are steadier.
    """

    style: float
    """Style exaggeration. Higher values amplify the speaker style."""

    use_speaker_boost: Annotated[bool, PropertyInfo(alias="useSpeakerBoost")]
    """Boost similarity to the original speaker at a small latency cost."""


class ElevenV4VoiceRunwayPreset(TypedDict, total=False):
    """A voice preset from the RunwayML API."""

    preset_id: Required[
        Annotated[
            Literal[
                "Maya",
                "Arjun",
                "Serene",
                "Bernard",
                "Billy",
                "Mark",
                "Clint",
                "Mabel",
                "Chad",
                "Leslie",
                "Eleanor",
                "Elias",
                "Elliot",
                "Grungle",
                "Brodie",
                "Sandra",
                "Kirk",
                "Kylie",
                "Lara",
                "Lisa",
                "Malachi",
                "Marlene",
                "Martin",
                "Miriam",
                "Monster",
                "Paula",
                "Pip",
                "Rusty",
                "Ragnar",
                "Xylar",
                "Maggie",
                "Jack",
                "Katie",
                "Noah",
                "James",
                "Rina",
                "Ella",
                "Mariah",
                "Frank",
                "Claudia",
                "Niki",
                "Vincent",
                "Kendrick",
                "Myrna",
                "Tom",
                "Wanda",
                "Benjamin",
                "Kiana",
                "Rachel",
            ],
            PropertyInfo(alias="presetId"),
        ]
    ]
    """The preset voice ID to use for the generated speech."""

    type: Required[Literal["runway-preset"]]


class ElevenV4VoiceCustom(TypedDict, total=False):
    """A custom voice belonging to the authenticated organization."""

    id: Required[str]
    """The ID of a custom voice created via the Voices API."""

    type: Required[Literal["custom"]]


ElevenV4Voice: TypeAlias = Union[ElevenV4VoiceRunwayPreset, ElevenV4VoiceCustom]


class Gemini3_8FlashTts(TypedDict, total=False):
    model: Required[Literal["gemini_3.8_flash_tts"]]

    turns: Required[Iterable[Gemini3_8FlashTtsTurn]]
    """The script, in the order it is spoken.

    Use one turn for a single speaker, or alternate speakers across turns for a
    dialogue.
    """

    voice_ids: Required[Annotated[SequenceNotStr[str], PropertyInfo(alias="voiceIds")]]
    """The Google voice for each speaker, such as "Kore" or "Puck".

    Pass one voice for a single speaker, or two for a dialogue.
    """

    language_code: Annotated[str, PropertyInfo(alias="languageCode")]
    """The language of the script, such as "en-US".

    When omitted, the model detects it.
    """


class Gemini3_8FlashTtsTurn(TypedDict, total=False):
    text: Required[str]
    """The words to speak in this turn."""

    speaker: int
    """The position in `voiceIds` of the voice that speaks this turn.

    Defaults to the first voice.
    """

    style: str
    """How this turn should be delivered, such as "calm and reassuring".

    It guides the delivery and is not read aloud.
    """


class Gemini3_8FlashLiteTts(TypedDict, total=False):
    model: Required[Literal["gemini_3.8_flash_lite_tts"]]

    turns: Required[Iterable[Gemini3_8FlashLiteTtsTurn]]
    """The script, in the order it is spoken.

    Use one turn for a single speaker, or alternate speakers across turns for a
    dialogue.
    """

    voice_ids: Required[Annotated[SequenceNotStr[str], PropertyInfo(alias="voiceIds")]]
    """The Google voice for each speaker, such as "Kore" or "Puck".

    Pass one voice for a single speaker, or two for a dialogue.
    """

    language_code: Annotated[str, PropertyInfo(alias="languageCode")]
    """The language of the script, such as "en-US".

    When omitted, the model detects it.
    """


class Gemini3_8FlashLiteTtsTurn(TypedDict, total=False):
    text: Required[str]
    """The words to speak in this turn."""

    speaker: int
    """The position in `voiceIds` of the voice that speaks this turn.

    Defaults to the first voice.
    """

    style: str
    """How this turn should be delivered, such as "calm and reassuring".

    It guides the delivery and is not read aloud.
    """


class ElevenMultilingualV2(TypedDict, total=False):
    model: Required[Literal["eleven_multilingual_v2"]]

    prompt_text: Required[Annotated[str, PropertyInfo(alias="promptText")]]
    """A non-empty string up to 1000 characters (measured in UTF-16 code units).

    This should describe in detail what should appear in the output.
    """

    voice: Required[ElevenMultilingualV2Voice]
    """The voice to use for the generated speech."""


class ElevenMultilingualV2VoiceRunwayPreset(TypedDict, total=False):
    """A voice preset from the RunwayML API."""

    preset_id: Required[
        Annotated[
            Literal[
                "Maya",
                "Arjun",
                "Serene",
                "Bernard",
                "Billy",
                "Mark",
                "Clint",
                "Mabel",
                "Chad",
                "Leslie",
                "Eleanor",
                "Elias",
                "Elliot",
                "Grungle",
                "Brodie",
                "Sandra",
                "Kirk",
                "Kylie",
                "Lara",
                "Lisa",
                "Malachi",
                "Marlene",
                "Martin",
                "Miriam",
                "Monster",
                "Paula",
                "Pip",
                "Rusty",
                "Ragnar",
                "Xylar",
                "Maggie",
                "Jack",
                "Katie",
                "Noah",
                "James",
                "Rina",
                "Ella",
                "Mariah",
                "Frank",
                "Claudia",
                "Niki",
                "Vincent",
                "Kendrick",
                "Myrna",
                "Tom",
                "Wanda",
                "Benjamin",
                "Kiana",
                "Rachel",
            ],
            PropertyInfo(alias="presetId"),
        ]
    ]
    """The preset voice ID to use for the generated speech."""

    type: Required[Literal["runway-preset"]]


class ElevenMultilingualV2VoiceCustom(TypedDict, total=False):
    """A custom voice belonging to the authenticated organization."""

    id: Required[str]
    """The ID of a custom voice created via the Voices API."""

    type: Required[Literal["custom"]]


ElevenMultilingualV2Voice: TypeAlias = Union[ElevenMultilingualV2VoiceRunwayPreset, ElevenMultilingualV2VoiceCustom]


class ElevenV3(TypedDict, total=False):
    model: Required[Literal["eleven_v3"]]

    prompt_text: Required[Annotated[str, PropertyInfo(alias="promptText")]]
    """The text to convert to speech.

    You can include expressive audio tags like [laughs] or [whispers] in the script.
    """

    voice: Required[ElevenV3Voice]
    """The voice to use for the generated speech."""

    apply_text_normalization: Annotated[Literal["auto", "on", "off"], PropertyInfo(alias="applyTextNormalization")]
    """Text normalization mode: 'auto', 'on', or 'off' (e.g. spelling out numbers)."""

    language_code: Annotated[str, PropertyInfo(alias="languageCode")]
    """ISO 639-1 language code to enforce pronunciation and normalization."""

    seed: int
    """Optional seed for more deterministic output (0–4294967295). Not guaranteed."""

    similarity_boost: Annotated[float, PropertyInfo(alias="similarityBoost")]
    """How closely the output tracks the original speaker (0–1).

    Maps to ElevenLabs similarity_boost.
    """

    speed: float
    """Speech speed multiplier (0.7–1.2).

    1.0 is default; values below slow down and above speed up.
    """

    stability: float
    """Voice stability (0–1).

    Lower values allow broader emotional range; higher values are steadier.
    """

    style: float
    """Style exaggeration (0–1). Higher values amplify the speaker style."""

    use_speaker_boost: Annotated[bool, PropertyInfo(alias="useSpeakerBoost")]
    """Boost similarity to the original speaker at a small latency cost."""


class ElevenV3VoiceRunwayPreset(TypedDict, total=False):
    """A voice preset from the RunwayML API."""

    preset_id: Required[
        Annotated[
            Literal[
                "Maya",
                "Arjun",
                "Serene",
                "Bernard",
                "Billy",
                "Mark",
                "Clint",
                "Mabel",
                "Chad",
                "Leslie",
                "Eleanor",
                "Elias",
                "Elliot",
                "Grungle",
                "Brodie",
                "Sandra",
                "Kirk",
                "Kylie",
                "Lara",
                "Lisa",
                "Malachi",
                "Marlene",
                "Martin",
                "Miriam",
                "Monster",
                "Paula",
                "Pip",
                "Rusty",
                "Ragnar",
                "Xylar",
                "Maggie",
                "Jack",
                "Katie",
                "Noah",
                "James",
                "Rina",
                "Ella",
                "Mariah",
                "Frank",
                "Claudia",
                "Niki",
                "Vincent",
                "Kendrick",
                "Myrna",
                "Tom",
                "Wanda",
                "Benjamin",
                "Kiana",
                "Rachel",
            ],
            PropertyInfo(alias="presetId"),
        ]
    ]
    """The preset voice ID to use for the generated speech."""

    type: Required[Literal["runway-preset"]]


class ElevenV3VoiceCustom(TypedDict, total=False):
    """A custom voice belonging to the authenticated organization."""

    id: Required[str]
    """The ID of a custom voice created via the Voices API."""

    type: Required[Literal["custom"]]


ElevenV3Voice: TypeAlias = Union[ElevenV3VoiceRunwayPreset, ElevenV3VoiceCustom]


class ElevenV4Turbo(TypedDict, total=False):
    model: Required[Literal["eleven_v4_turbo"]]

    prompt_text: Required[Annotated[str, PropertyInfo(alias="promptText")]]
    """The text to convert to speech.

    You can include expressive audio tags like [laughs], [whispers], or [pause] in
    the script.
    """

    voice: Required[ElevenV4TurboVoice]
    """The voice to use for the generated speech."""

    language_code: Annotated[str, PropertyInfo(alias="languageCode")]
    """Language code to enforce pronunciation, such as "en" or "pt".

    A regional code such as "pt-BR" is read as its language.
    """

    next_text: Annotated[str, PropertyInfo(alias="nextText")]
    """
    Text that comes after this request, so the speech can lead into a later
    generation.
    """

    previous_text: Annotated[str, PropertyInfo(alias="previousText")]
    """
    Text that comes before this request, so the speech can continue from an earlier
    generation.
    """

    seed: int
    """Optional seed for more consistent output.

    The same seed and settings tend to sound alike, but it is not guaranteed.
    """

    similarity_boost: Annotated[float, PropertyInfo(alias="similarityBoost")]
    """How closely the output tracks the original speaker."""

    speed: float
    """Speech speed multiplier.

    Values below 1 slow the speech down, and values above 1 speed it up.
    """

    stability: float
    """Voice stability.

    Lower values allow broader emotional range; higher values are steadier.
    """

    style: float
    """Style exaggeration. Higher values amplify the speaker style."""

    use_speaker_boost: Annotated[bool, PropertyInfo(alias="useSpeakerBoost")]
    """Boost similarity to the original speaker at a small latency cost."""


class ElevenV4TurboVoiceRunwayPreset(TypedDict, total=False):
    """A voice preset from the RunwayML API."""

    preset_id: Required[
        Annotated[
            Literal[
                "Maya",
                "Arjun",
                "Serene",
                "Bernard",
                "Billy",
                "Mark",
                "Clint",
                "Mabel",
                "Chad",
                "Leslie",
                "Eleanor",
                "Elias",
                "Elliot",
                "Grungle",
                "Brodie",
                "Sandra",
                "Kirk",
                "Kylie",
                "Lara",
                "Lisa",
                "Malachi",
                "Marlene",
                "Martin",
                "Miriam",
                "Monster",
                "Paula",
                "Pip",
                "Rusty",
                "Ragnar",
                "Xylar",
                "Maggie",
                "Jack",
                "Katie",
                "Noah",
                "James",
                "Rina",
                "Ella",
                "Mariah",
                "Frank",
                "Claudia",
                "Niki",
                "Vincent",
                "Kendrick",
                "Myrna",
                "Tom",
                "Wanda",
                "Benjamin",
                "Kiana",
                "Rachel",
            ],
            PropertyInfo(alias="presetId"),
        ]
    ]
    """The preset voice ID to use for the generated speech."""

    type: Required[Literal["runway-preset"]]


class ElevenV4TurboVoiceCustom(TypedDict, total=False):
    """A custom voice belonging to the authenticated organization."""

    id: Required[str]
    """The ID of a custom voice created via the Voices API."""

    type: Required[Literal["custom"]]


ElevenV4TurboVoice: TypeAlias = Union[ElevenV4TurboVoiceRunwayPreset, ElevenV4TurboVoiceCustom]

TextToSpeechCreateParams: TypeAlias = Union[
    SeedAudio, ElevenV4, Gemini3_8FlashTts, Gemini3_8FlashLiteTts, ElevenMultilingualV2, ElevenV3, ElevenV4Turbo
]
