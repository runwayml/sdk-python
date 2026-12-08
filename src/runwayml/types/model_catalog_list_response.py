# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, List, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = [
    "ModelCatalogListResponse",
    "Model",
    "ModelEntry",
    "ModelEntryPrice",
    "UngroupedEntry",
    "UngroupedEntryPrice",
]


class ModelEntryPrice(BaseModel):
    """Advertised credit pricing for a model on this endpoint."""

    credits: float
    """Base or default rate in the declared unit.

    Caller-selected options such as audio, higher resolutions, reference inputs, or
    per-task minimums can increase cost.
    """

    unit: Literal[
        "credits_per_second",
        "credits_per_image",
        "credits_per_mesh",
        "credits_per_frame",
        "credits_per_input_character",
        "credits_per_output_second",
        "credits_per_input_second",
    ]
    """The billing unit that `credits` is quoted in."""

    default_credits: Optional[float] = FieldInfo(alias="defaultCredits", default=None)
    """Charge in credits when the request omits the billable quantity."""

    maximum_credits: Optional[float] = FieldInfo(alias="maximumCredits", default=None)
    """Highest rate in the declared unit when caller-selected options change the rate."""

    minimum_credits: Optional[float] = FieldInfo(alias="minimumCredits", default=None)
    """Known request-level minimum charge in credits."""

    quantity_rounding: Optional[Literal["floor", "ceil"]] = FieldInfo(alias="quantityRounding", default=None)
    """Rounding applied after dividing the billable quantity by `unitsPerCharge`."""

    units_per_charge: Optional[float] = FieldInfo(alias="unitsPerCharge", default=None)
    """Quantity of the declared unit covered by each `credits` charge; defaults to 1."""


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

    input_schema: Optional[Dict[str, object]] = FieldInfo(alias="inputSchema", default=None)
    """
    JSON Schema (draft-2020-12) for the request body accepted by `path` for this
    `model` value, tailored to the organization’s enabled features. Omitted unless
    `includeSchema=true` on an `available` advertised entry.
    """

    price: Optional[ModelEntryPrice] = None
    """Advertised credit pricing for a model on this endpoint."""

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


class UngroupedEntryPrice(BaseModel):
    """Advertised credit pricing for a model on this endpoint."""

    credits: float
    """Base or default rate in the declared unit.

    Caller-selected options such as audio, higher resolutions, reference inputs, or
    per-task minimums can increase cost.
    """

    unit: Literal[
        "credits_per_second",
        "credits_per_image",
        "credits_per_mesh",
        "credits_per_frame",
        "credits_per_input_character",
        "credits_per_output_second",
        "credits_per_input_second",
    ]
    """The billing unit that `credits` is quoted in."""

    default_credits: Optional[float] = FieldInfo(alias="defaultCredits", default=None)
    """Charge in credits when the request omits the billable quantity."""

    maximum_credits: Optional[float] = FieldInfo(alias="maximumCredits", default=None)
    """Highest rate in the declared unit when caller-selected options change the rate."""

    minimum_credits: Optional[float] = FieldInfo(alias="minimumCredits", default=None)
    """Known request-level minimum charge in credits."""

    quantity_rounding: Optional[Literal["floor", "ceil"]] = FieldInfo(alias="quantityRounding", default=None)
    """Rounding applied after dividing the billable quantity by `unitsPerCharge`."""

    units_per_charge: Optional[float] = FieldInfo(alias="unitsPerCharge", default=None)
    """Quantity of the declared unit covered by each `credits` charge; defaults to 1."""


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

    input_schema: Optional[Dict[str, object]] = FieldInfo(alias="inputSchema", default=None)
    """
    JSON Schema (draft-2020-12) for the request body accepted by `path` for this
    `model` value, tailored to the organization’s enabled features. Omitted unless
    `includeSchema=true` on an `available` advertised entry.
    """

    price: Optional[UngroupedEntryPrice] = None
    """Advertised credit pricing for a model on this endpoint."""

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
