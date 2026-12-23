from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .conflict_resolution import ConflictResolution


class BodyMergeABranchIntoATargetBranchV1ConvaiAgentsAgentIdBranchesSourceBranchIdMergePost(
    BaseModel
):
    """BodyMergeABranchIntoATargetBranchV1ConvaiAgentsAgentIdBranchesSourceBranchIdMergePost

    :param archive_source_branch: Whether to archive the source branch after merging, defaults to None
    :type archive_source_branch: bool, optional
    :param force: Keep the source branch's value for every conflict instead of sending `conflict_resolutions`, defaults to None
    :type force: bool, optional
    :param conflict_resolutions: Side to keep, or custom text where the conflict accepts it, for each conflict the preview reported. A merge or rebase with conflicts is rejected unless there is one for every conflict, sent with both tip ids. On a merge it can't be combined with `force`, which lets the source win every conflict instead., defaults to None
    :type conflict_resolutions: List[ConflictResolution], optional
    :param source_tip_id: Source branch tip version the conflicts were resolved against (`source_tip_version_id` of the preview). The request fails with 409 if the branch moved since., defaults to None
    :type source_tip_id: str, optional
    :param target_tip_id: Target branch tip version the conflicts were resolved against (`target_tip_version_id` of the preview). The request fails with 409 if the branch moved since., defaults to None
    :type target_tip_id: str, optional
    """

    archive_source_branch: Optional[bool] = Field(
        default=None, description="Whether to archive the source branch after merging"
    )
    force: Optional[bool] = Field(
        default=None,
        description="Keep the source branch's value for every conflict instead of sending `conflict_resolutions`",
    )
    conflict_resolutions: Optional[List[ConflictResolution]] = Field(
        default=None,
        description="Side to keep, or custom text where the conflict accepts it, for each conflict the preview reported. A merge or rebase with conflicts is rejected unless there is one for every conflict, sent with both tip ids. On a merge it can't be combined with `force`, which lets the source win every conflict instead.",
    )
    source_tip_id: Optional[str] = Field(
        default=None,
        description="Source branch tip version the conflicts were resolved against (`source_tip_version_id` of the preview). The request fails with 409 if the branch moved since.",
    )
    target_tip_id: Optional[str] = Field(
        default=None,
        description="Target branch tip version the conflicts were resolved against (`target_tip_version_id` of the preview). The request fails with 409 if the branch moved since.",
    )
