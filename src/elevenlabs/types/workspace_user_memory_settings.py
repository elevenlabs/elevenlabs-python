from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class WorkspaceUserMemorySettings(BaseModel):
    """Workspace-wide user memory policy, applied to the memory of every agent in it.

    :param retention_days: Days to retain a user's memories after their last conversation with an agent that has user memory on. None means the system default (365). A change applies to each user from their next such conversation. Unlimited retention is not expressible. Only a workspace admin can change it., defaults to None
    :type retention_days: int, optional
    """

    retention_days: Optional[int] = Field(
        default=None,
        description="Days to retain a user's memories after their last conversation with an agent that has user memory on. None means the system default (365). A change applies to each user from their next such conversation. Unlimited retention is not expressible. Only a workspace admin can change it.",
    )
