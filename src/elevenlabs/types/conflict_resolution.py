from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .conflict_resolution_choice import ConflictResolutionChoice


class ConflictResolution(BaseModel):
    """ConflictResolution

    :param conflict_id: `id` of the conflict this resolves, as the merge or rebase preview reported it.
    :type conflict_id: str
    :param choice: choice
    :type choice: ConflictResolutionChoice
    :param custom_value: Text to keep when `choice` is `custom`, or for a procedure conflict the id of the procedure version to pin. Only conflicts with `accepts_custom_value` take one., defaults to None
    :type custom_value: str, optional
    """

    conflict_id: str = Field(
        description="`id` of the conflict this resolves, as the merge or rebase preview reported it."
    )
    choice: ConflictResolutionChoice
    custom_value: Optional[str] = Field(
        default=None,
        description="Text to keep when `choice` is `custom`, or for a procedure conflict the id of the procedure version to pin. Only conflicts with `accepts_custom_value` take one.",
    )
