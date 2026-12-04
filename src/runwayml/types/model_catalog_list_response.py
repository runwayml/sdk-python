# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = ["ModelCatalogListResponse", "Model", "ModelEntry", "UngroupedEntry"]


class ModelEntry(BaseModel):
    """
    A `model` value one endpoint accepts, and whether the organization may request it there.
    """

    path: str
    """The endpoint path that accepts this `model` value."""

    request_name: str = FieldInfo(alias="requestName")
    """The value to send as `model` in a request to `path`."""

    state: Literal["available", "gated"]
    """
    `available` when model admission accepts this `model` value on this endpoint for
    the organization now. `gated` when admission refuses it for a workspace policy
    or because the task it runs has been retired, explained in `reason`; a `model`
    value not yet announced is never `gated`. Admission does not cover the checks a
    request meets later at submission, which refuse with their own errors.
    """

    reason: Optional[str] = None
    """Why a request for a gated model would be refused."""

    reason_code: Optional[str] = FieldInfo(alias="reasonCode", default=None)
    """
    A stable code for `reason` on a gated entry, for clients that write their own
    message. Known codes: `sunset` when admission refuses because the task it runs
    has been retired; `admin_disabled`, `runway_disabled`, `not_purchased` or
    `region_restricted` when a workspace policy refuses it (`runway_disabled` when
    Runway turned the model off for the workspace and its admins cannot turn it on).
    New codes may be added; treat a code you do not recognize as absent and show
    `reason`.
    """


class Model(BaseModel):
    """A model, with the endpoints and `model` values that request it."""

    id: str
    """The model's catalog identifier."""

    entries: List[ModelEntry]
    """Each endpoint and `model` value for this model, each answered on its own."""

    medium: Literal["image", "video", "audio", "mesh"]
    """The kind of media the model produces."""

    name: str
    """The model's display name."""


class UngroupedEntry(BaseModel):
    """
    A `model` value one endpoint accepts, and whether the organization may request it there.
    """

    path: str
    """The endpoint path that accepts this `model` value."""

    request_name: str = FieldInfo(alias="requestName")
    """The value to send as `model` in a request to `path`."""

    state: Literal["available", "gated"]
    """
    `available` when model admission accepts this `model` value on this endpoint for
    the organization now. `gated` when admission refuses it for a workspace policy
    or because the task it runs has been retired, explained in `reason`; a `model`
    value not yet announced is never `gated`. Admission does not cover the checks a
    request meets later at submission, which refuse with their own errors.
    """

    reason: Optional[str] = None
    """Why a request for a gated model would be refused."""

    reason_code: Optional[str] = FieldInfo(alias="reasonCode", default=None)
    """
    A stable code for `reason` on a gated entry, for clients that write their own
    message. Known codes: `sunset` when admission refuses because the task it runs
    has been retired; `admin_disabled`, `runway_disabled`, `not_purchased` or
    `region_restricted` when a workspace policy refuses it (`runway_disabled` when
    Runway turned the model off for the workspace and its admins cannot turn it on).
    New codes may be added; treat a code you do not recognize as absent and show
    `reason`.
    """


class ModelCatalogListResponse(BaseModel):
    models: List[Model]
    """
    The models the organization has access to, with an entry per endpoint and
    `model` value. A `model` value admission refuses on an endpoint for a reason
    other than a workspace policy or a retired task, such as no access, has no
    entry. Deprecated and retired `model` values have no entry, and neither does a
    `model` value not yet announced that admission refuses.
    """

    schema_version: Literal[1] = FieldInfo(alias="schemaVersion")

    ungrouped_entries: List[UngroupedEntry] = FieldInfo(alias="ungroupedEntries")
    """
    Entries for `model` values that belong to no model listed in `models`, including
    every `model` value not yet announced.
    """
