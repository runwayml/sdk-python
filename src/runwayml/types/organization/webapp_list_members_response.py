# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Optional
from datetime import date, datetime
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = ["WebappListMembersResponse"]


class WebappListMembersResponse(BaseModel):
    deactivation_reason: Optional[Literal["removed", "invite_ended", "suspended"]] = FieldInfo(
        alias="deactivationReason", default=None
    )
    """Why the membership is `deactivated`.

    `removed`: the member was removed from the workspace. `invite_ended`: the invite
    was declined or revoked, which are recorded the same way. `suspended`: the user
    is suspended. `null` unless `status` is `deactivated`.
    """

    deprovisioned_at: Optional[datetime] = FieldInfo(alias="deprovisionedAt", default=None)
    """
    Approximately when the member was removed, or the invite was declined or
    revoked: the membership's last change. `null` when the membership was not ended,
    including for a suspended user.
    """

    email: str
    """Email of the member, or the email the invite was sent to."""

    last_active_date: Optional[date] = FieldInfo(alias="lastActiveDate", default=None)
    """
    Last UTC date the member used Runway, on the web or mobile app and in any
    workspace. `null` when they never accepted the invite or have no recorded
    activity.
    """

    membership_id: int = FieldInfo(alias="membershipId")
    """Unique ID of the membership.

    Stable across requests, so use it to update a member's row between pulls.
    """

    provisioned_at: datetime = FieldInfo(alias="provisionedAt")
    """When the member was added, or when the invite was sent."""

    role: Literal["viewer", "editor", "admin", "non-generating-admin"]
    """Role in the workspace. `non-generating-admin` is a Billing Admin."""

    status: Literal["active", "invited", "deactivated"]
    """`active`: a member of the workspace.

    `invited`: invited, and the invite is not accepted yet. `deactivated`: no longer
    a member; `deactivationReason` says why.
    """

    user_id: Optional[int] = FieldInfo(alias="userId", default=None)
    """ID of the member's Runway user.

    It doesn't change when their email does. `null` for an invite to an email with
    no Runway account yet.
    """

    workspace_id: int = FieldInfo(alias="workspaceId")
    """ID of the workspace."""

    workspace_name: str = FieldInfo(alias="workspaceName")
    """Name of the workspace."""
