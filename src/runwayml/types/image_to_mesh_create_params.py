# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union, Iterable
from typing_extensions import Literal, Required, Annotated, TypeAlias, TypedDict

from .._utils import PropertyInfo

__all__ = [
    "ImageToMeshCreateParams",
    "Tripo3dH3_1",
    "Tripo3dH3_1ReferenceImage",
    "Hunyuan3d3_1Pro",
    "Hunyuan3d3_1ProReferenceImage",
    "Trellis2",
]


class Tripo3dH3_1(TypedDict, total=False):
    model: Required[Literal["tripo3d_h3_1"]]

    reference_images: Required[Annotated[Iterable[Tripo3dH3_1ReferenceImage], PropertyInfo(alias="referenceImages")]]

    auto_size: Annotated[bool, PropertyInfo(alias="autoSize")]
    """Estimate the physical size of the object."""

    face_limit: Annotated[int, PropertyInfo(alias="faceLimit")]
    """The maximum number of faces in the generated mesh."""

    geometry_quality: Annotated[Literal["standard", "detailed"], PropertyInfo(alias="geometryQuality")]

    model_seed: Annotated[int, PropertyInfo(alias="modelSeed")]

    orientation: Literal["default", "align_image"]

    pbr: bool
    """Generate physically based materials for the mesh."""

    texture: bool
    """Generate textures for the mesh. PBR also enables textures."""

    texture_alignment: Annotated[Literal["original_image", "geometry"], PropertyInfo(alias="textureAlignment")]

    texture_quality: Annotated[Literal["standard", "detailed"], PropertyInfo(alias="textureQuality")]

    texture_seed: Annotated[int, PropertyInfo(alias="textureSeed")]


class Tripo3dH3_1ReferenceImage(TypedDict, total=False):
    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:image/png;base64,...`, up to 5MB) containing an encoded image. See
    [our docs](/assets/inputs#images) on image inputs for more information.
    """

    type: Literal["front", "left", "back", "right"]


class Hunyuan3d3_1Pro(TypedDict, total=False):
    model: Required[Literal["hunyuan_3d_3_1_pro"]]

    reference_images: Required[
        Annotated[Iterable[Hunyuan3d3_1ProReferenceImage], PropertyInfo(alias="referenceImages")]
    ]

    enable_pbr: Annotated[bool, PropertyInfo(alias="enablePbr")]
    """Generate physically based materials for a textured model."""

    face_count: Annotated[int, PropertyInfo(alias="faceCount")]
    """The target number of faces in the generated mesh."""

    generate_type: Annotated[Literal["Normal", "Geometry"], PropertyInfo(alias="generateType")]
    """Generate a textured model or geometry without textures."""


class Hunyuan3d3_1ProReferenceImage(TypedDict, total=False):
    uri: Required[str]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:image/png;base64,...`, up to 5MB) containing an encoded image. See
    [our docs](/assets/inputs#images) on image inputs for more information.
    """

    type: Literal["front", "back", "left", "right", "top", "bottom", "left_front", "right_front"]


class Trellis2(TypedDict, total=False):
    image_uri: Required[Annotated[str, PropertyInfo(alias="imageUri")]]
    """A HTTPS URL, Runway upload URI, or base64 data URI (e.g.

    `data:image/png;base64,...`, up to 5MB) containing an encoded image. See
    [our docs](/assets/inputs#images) on image inputs for more information.
    """

    model: Required[Literal["trellis_2"]]

    decimation_target: Annotated[int, PropertyInfo(alias="decimationTarget")]

    remesh: bool

    resolution: Literal[512, 1024, 1536]

    seed: int

    texture_size: Annotated[Literal[1024, 2048, 4096], PropertyInfo(alias="textureSize")]


ImageToMeshCreateParams: TypeAlias = Union[Tripo3dH3_1, Hunyuan3d3_1Pro, Trellis2]
