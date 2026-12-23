from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .branch_protection_status import BranchProtectionStatus


class BodyUpdateAgentBranchV1ConvaiAgentsAgentIdBranchesBranchIdPatch(BaseModel):
    """BodyUpdateAgentBranchV1ConvaiAgentsAgentIdBranchesBranchIdPatch

    :param name: New name for the branch. Must be unique within the agent., defaults to None
    :type name: str, optional
    :param description: New description for the branch. Pass an empty string to clear it., defaults to None
    :type description: str, optional
    :param is_archived: Whether the branch should be archived, defaults to None
    :type is_archived: bool, optional
    :param protection_status: The protection level for the branch, defaults to None
    :type protection_status: BranchProtectionStatus, optional
    :param auto_rebase: When true, rebase this branch automatically after each new version of the branch it is kept in sync with (`sync_branch_id`, main by default). Cannot be enabled on the main branch, or while this branch is more protected than a non-main branch it is kept in sync with., defaults to None
    :type auto_rebase: bool, optional
    :param sync_branch_id: ID of the branch to keep this branch in sync with: while `auto_rebase` is on, its new versions are pulled in automatically and commit counts compare against it. Pass the main branch's ID to sync with main again. Must be the main branch or the active branch this branch was created from (`parent_branch_id`). At most 10 branches can be kept in sync with one another in a row. Cannot be set on the main branch., defaults to None
    :type sync_branch_id: str, optional
    """

    name: Optional[str] = Field(
        default=None,
        description="New name for the branch. Must be unique within the agent.",
    )
    description: Optional[str] = Field(
        default=None,
        description="New description for the branch. Pass an empty string to clear it.",
    )
    is_archived: Optional[bool] = Field(
        default=None, description="Whether the branch should be archived"
    )
    protection_status: Optional[BranchProtectionStatus] = Field(
        default=None, description="The protection level for the branch"
    )
    auto_rebase: Optional[bool] = Field(
        default=None,
        description="When true, rebase this branch automatically after each new version of the branch it is kept in sync with (`sync_branch_id`, main by default). Cannot be enabled on the main branch, or while this branch is more protected than a non-main branch it is kept in sync with.",
    )
    sync_branch_id: Optional[str] = Field(
        default=None,
        description="ID of the branch to keep this branch in sync with: while `auto_rebase` is on, its new versions are pulled in automatically and commit counts compare against it. Pass the main branch's ID to sync with main again. Must be the main branch or the active branch this branch was created from (`parent_branch_id`). At most 10 branches can be kept in sync with one another in a row. Cannot be set on the main branch.",
    )
