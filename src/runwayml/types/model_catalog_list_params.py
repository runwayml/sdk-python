# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Annotated, TypedDict

from .._utils import PropertyInfo

__all__ = ["ModelCatalogListParams"]


class ModelCatalogListParams(TypedDict, total=False):
    endpoint: str
    """
    Filter entries to a single generation endpoint path (for example
    `/v1/text_to_image`). Returns 400 if the endpoint is unknown.
    """

    include_price: Annotated[Literal["true", "false"], PropertyInfo(alias="includePrice")]
    """
    When `true`, include advertised credit pricing (`price`) for each `available`
    advertised entry.
    """

    include_schema: Annotated[Literal["true", "false"], PropertyInfo(alias="includeSchema")]
    """
    When `true`, include a draft-2020-12 JSON Schema (`inputSchema`) for each
    `available` advertised entry. Covers static request shape; submit-time asset,
    cross-field, and policy checks still apply.
    """

    model: str
    """Filter entries to a single `model` request name (for example `gen4_image`)."""
