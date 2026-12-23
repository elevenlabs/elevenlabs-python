from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .auto_rebase_attempt import AutoRebaseAttempt


class BranchSyncStatus(BaseModel):
    """BranchSyncStatus

    :param branch_id: ID of the branch this branch is kept in sync with: while `auto_rebase` is on, its new versions are pulled in automatically and commit counts compare against it. The main branch unless another was chosen. While the chosen branch is archived this still names it, and main is used in its place.
    :type branch_id: str
    :param last_attempt: Latest automatic attempt to pull the synced branch's new versions in, run after each of them. Null when none has run since sync was turned on., defaults to None
    :type last_attempt: AutoRebaseAttempt, optional
    """

    branch_id: str = Field(
        description="ID of the branch this branch is kept in sync with: while `auto_rebase` is on, its new versions are pulled in automatically and commit counts compare against it. The main branch unless another was chosen. While the chosen branch is archived this still names it, and main is used in its place."
    )
    last_attempt: Optional[AutoRebaseAttempt] = Field(
        default=None,
        description="Latest automatic attempt to pull the synced branch's new versions in, run after each of them. Null when none has run since sync was turned on.",
    )
