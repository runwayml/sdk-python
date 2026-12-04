# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union, Iterable
from typing_extensions import Literal, Required, Annotated, TypeAlias, TypedDict

from ..._utils import PropertyInfo

__all__ = [
    "MeshCreateParams",
    "Input",
    "InputFromText",
    "InputFromReferenceImages",
    "InputFromReferenceImagesReferenceImage",
]


class MeshCreateParams(TypedDict, total=False):
    config_id: Required[Annotated[str, PropertyInfo(alias="configId")]]
    """The slug of a saved Model Router config to route this request with."""

    input: Required[Input]
    """Generate a GLB mesh from either text or views of the same object, not both."""


class InputFromText(TypedDict, total=False):
    prompt_text: Required[Annotated[str, PropertyInfo(alias="promptText")]]

    auto_size: Annotated[bool, PropertyInfo(alias="autoSize")]

    face_limit: Annotated[int, PropertyInfo(alias="faceLimit")]
    """
    Maximum face count: 1,500,000 with standard geometry or 2,000,000 with detailed
    geometry.
    """

    geometry_quality: Annotated[Literal["standard", "detailed"], PropertyInfo(alias="geometryQuality")]

    image_seed: Annotated[int, PropertyInfo(alias="imageSeed")]

    model_seed: Annotated[int, PropertyInfo(alias="modelSeed")]

    orientation: Literal["default", "align_image"]

    pbr: bool

    reference_images: Annotated[object, PropertyInfo(alias="referenceImages")]

    texture: bool

    texture_alignment: Annotated[Literal["original_image", "geometry"], PropertyInfo(alias="textureAlignment")]

    texture_quality: Annotated[Literal["standard", "detailed"], PropertyInfo(alias="textureQuality")]

    texture_seed: Annotated[int, PropertyInfo(alias="textureSeed")]


class InputFromReferenceImagesReferenceImage(TypedDict, total=False):
    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:image/png;base64,...`, up to 5MB) containing an encoded image. See
    [our docs](/assets/inputs#images) on image inputs for more information.
    """

    type: Literal["front", "left", "back", "right"]


class InputFromReferenceImages(TypedDict, total=False):
    reference_images: Required[
        Annotated[Iterable[InputFromReferenceImagesReferenceImage], PropertyInfo(alias="referenceImages")]
    ]

    auto_size: Annotated[bool, PropertyInfo(alias="autoSize")]

    face_limit: Annotated[int, PropertyInfo(alias="faceLimit")]
    """
    Maximum face count: 1,500,000 with standard geometry or 2,000,000 with detailed
    geometry.
    """

    geometry_quality: Annotated[Literal["standard", "detailed"], PropertyInfo(alias="geometryQuality")]

    image_seed: Annotated[int, PropertyInfo(alias="imageSeed")]

    model_seed: Annotated[int, PropertyInfo(alias="modelSeed")]

    orientation: Literal["default", "align_image"]

    pbr: bool

    prompt_text: Annotated[object, PropertyInfo(alias="promptText")]

    texture: bool

    texture_alignment: Annotated[Literal["original_image", "geometry"], PropertyInfo(alias="textureAlignment")]

    texture_quality: Annotated[Literal["standard", "detailed"], PropertyInfo(alias="textureQuality")]

    texture_seed: Annotated[int, PropertyInfo(alias="textureSeed")]


Input: TypeAlias = Union[InputFromText, InputFromReferenceImages]
