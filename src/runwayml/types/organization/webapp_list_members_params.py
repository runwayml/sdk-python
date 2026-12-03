# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Annotated, TypedDict

from ..._utils import PropertyInfo

__all__ = ["WebappListMembersParams"]


class WebappListMembersParams(TypedDict, total=False):
    cursor: str
    """Cursor from a previous response for fetching the next page of results."""

    limit: int
    """The maximum number of items to return per page."""

    organization_id: Annotated[str, PropertyInfo(alias="organizationId")]
    """Organization to report on.

    Optional when this API project is linked to a single organization; required when
    it is linked to more than one. If it is missing then, the 400 response lists the
    IDs and names of the linked organizations in `details.organizations`.
    """

    workspace_ids: Annotated[str, PropertyInfo(alias="workspaceIds")]
    """
    Restrict results to these workspace IDs, as a comma-separated list of up to 50
    IDs. Defaults to every workspace you administer in the organization.
    """
