from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .branch_protection_status import BranchProtectionStatus
from .branch_sync_status import BranchSyncStatus
from .resource_access_info import ResourceAccessInfo


class AgentBranchSummary(BaseModel):
    """AgentBranchSummary

    :param id: id
    :type id: str
    :param name: name
    :type name: str
    :param agent_id: agent_id
    :type agent_id: str
    :param description: description
    :type description: str
    :param created_at: created_at
    :type created_at: int
    :param last_committed_at: last_committed_at
    :type last_committed_at: int
    :param is_archived: is_archived
    :type is_archived: bool
    :param protection_status: protection_status, defaults to None
    :type protection_status: BranchProtectionStatus, optional
    :param auto_rebase: auto_rebase, defaults to None
    :type auto_rebase: bool, optional
    :param sync_status: Set while the branch is kept in sync with another branch: automatically (`auto_rebase`), or with a chosen branch other than main. Null otherwise., defaults to None
    :type sync_status: BranchSyncStatus, optional
    :param access_info: Access information for the branch, defaults to None
    :type access_info: ResourceAccessInfo, optional
    :param current_live_percentage: Percentage of traffic live on the branch, defaults to None
    :type current_live_percentage: float, optional
    :param parent_branch_id: ID of the parent branch, defaults to None
    :type parent_branch_id: str, optional
    :param base_branch_id: ID of the branch `commits_ahead` and `commits_behind` compare against: the branch it was created from, or the branch it is kept in sync with while `auto_rebase` is on (main when that branch is archived). Null for main itself., defaults to None
    :type base_branch_id: str, optional
    :param draft_exists: Whether a draft exists for the branch, defaults to None
    :type draft_exists: bool, optional
    :param draft_created_at: Unix seconds when the caller's draft on this branch was first created, or null when they have no draft. A draft created before last_committed_at was written against a config the branch has since moved past, so it may not reflect the current one., defaults to None
    :type draft_created_at: int, optional
    :param draft_is_behind_tip: Whether the caller's draft on this branch was created before the branch's last commit, meaning it was written against a config the branch has since moved past and may not reflect the current one., defaults to None
    :type draft_is_behind_tip: bool, optional
    :param calls_7_d: Number of calls in the last 7 days, defaults to None
    :type calls_7_d: int, optional
    :param commits_ahead: Number of commits on this branch not yet on its base branch: the branch it was created from, or the branch it is kept in sync with while `auto_rebase` is on (main when that branch is archived). Relative to their common ancestor. Null if it could not be computed (e.g. no common ancestor, or the branch history exceeds the comparison budget)., defaults to None
    :type commits_ahead: int, optional
    :param commits_behind: Number of commits on its base branch not yet incorporated into this branch. The base branch is the branch it was created from, or the branch it is kept in sync with while `auto_rebase` is on (main when that branch is archived). Relative to their common ancestor. Null if it could not be computed (e.g. no common ancestor, or the branch history exceeds the comparison budget)., defaults to None
    :type commits_behind: int, optional
    :param merged_into_branch_id: ID of the branch this branch's tip version was merged into, if any, defaults to None
    :type merged_into_branch_id: str, optional
    """

    id: str
    name: str
    agent_id: str
    description: str
    created_at: int
    last_committed_at: int
    is_archived: bool
    protection_status: Optional[BranchProtectionStatus] = Field(default=None)
    auto_rebase: Optional[bool] = Field(default=None)
    sync_status: Optional[BranchSyncStatus] = Field(
        default=None,
        description="Set while the branch is kept in sync with another branch: automatically (`auto_rebase`), or with a chosen branch other than main. Null otherwise.",
    )
    access_info: Optional[ResourceAccessInfo] = Field(
        default=None, description="Access information for the branch"
    )
    current_live_percentage: Optional[float] = Field(
        default=None, description="Percentage of traffic live on the branch"
    )
    parent_branch_id: Optional[str] = Field(
        default=None, description="ID of the parent branch"
    )
    base_branch_id: Optional[str] = Field(
        default=None,
        description="ID of the branch `commits_ahead` and `commits_behind` compare against: the branch it was created from, or the branch it is kept in sync with while `auto_rebase` is on (main when that branch is archived). Null for main itself.",
    )
    draft_exists: Optional[bool] = Field(
        default=None, description="Whether a draft exists for the branch"
    )
    draft_created_at: Optional[int] = Field(
        default=None,
        description="Unix seconds when the caller's draft on this branch was first created, or null when they have no draft. A draft created before last_committed_at was written against a config the branch has since moved past, so it may not reflect the current one.",
    )
    draft_is_behind_tip: Optional[bool] = Field(
        default=None,
        description="Whether the caller's draft on this branch was created before the branch's last commit, meaning it was written against a config the branch has since moved past and may not reflect the current one.",
    )
    calls_7_d: Optional[int] = Field(
        validation_alias="calls_7d",
        serialization_alias="calls_7d",
        default=None,
        description="Number of calls in the last 7 days",
    )
    commits_ahead: Optional[int] = Field(
        default=None,
        description="Number of commits on this branch not yet on its base branch: the branch it was created from, or the branch it is kept in sync with while `auto_rebase` is on (main when that branch is archived). Relative to their common ancestor. Null if it could not be computed (e.g. no common ancestor, or the branch history exceeds the comparison budget).",
    )
    commits_behind: Optional[int] = Field(
        default=None,
        description="Number of commits on its base branch not yet incorporated into this branch. The base branch is the branch it was created from, or the branch it is kept in sync with while `auto_rebase` is on (main when that branch is archived). Relative to their common ancestor. Null if it could not be computed (e.g. no common ancestor, or the branch history exceeds the comparison budget).",
    )
    merged_into_branch_id: Optional[str] = Field(
        default=None,
        description="ID of the branch this branch's tip version was merged into, if any",
    )
