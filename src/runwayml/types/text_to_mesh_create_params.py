# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from typing_extensions import Literal, Required, Annotated, TypeAlias, TypedDict

from .._utils import PropertyInfo

__all__ = ["TextToMeshCreateParams", "Tripo3dH3_1", "Hunyuan3d3_1Pro"]


class Tripo3dH3_1(TypedDict, total=False):
    model: Required[Literal["tripo3d_h3_1"]]

    prompt_text: Required[Annotated[str, PropertyInfo(alias="promptText")]]

    auto_size: Annotated[bool, PropertyInfo(alias="autoSize")]
    """Estimate the physical size of the object."""

    face_limit: Annotated[int, PropertyInfo(alias="faceLimit")]
    """The maximum number of faces in the generated mesh."""

    geometry_quality: Annotated[Literal["standard", "detailed"], PropertyInfo(alias="geometryQuality")]

    image_seed: Annotated[int, PropertyInfo(alias="imageSeed")]

    model_seed: Annotated[int, PropertyInfo(alias="modelSeed")]

    pbr: bool
    """Generate physically based materials for the mesh."""

    texture: bool
    """Generate textures for the mesh. PBR also enables textures."""

    texture_quality: Annotated[Literal["standard", "detailed"], PropertyInfo(alias="textureQuality")]

    texture_seed: Annotated[int, PropertyInfo(alias="textureSeed")]


class Hunyuan3d3_1Pro(TypedDict, total=False):
    model: Required[Literal["hunyuan_3d_3_1_pro"]]

    prompt_text: Required[Annotated[str, PropertyInfo(alias="promptText")]]

    enable_pbr: Annotated[bool, PropertyInfo(alias="enablePbr")]
    """Generate physically based materials for a textured model."""

    face_count: Annotated[int, PropertyInfo(alias="faceCount")]
    """The target number of faces in the generated mesh."""

    generate_type: Annotated[Literal["Normal", "Geometry"], PropertyInfo(alias="generateType")]
    """Generate a textured model or geometry without textures."""


TextToMeshCreateParams: TypeAlias = Union[Tripo3dH3_1, Hunyuan3d3_1Pro]
