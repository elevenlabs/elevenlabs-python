from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class DubbingTargetSegmentUpdateRequest(BaseModel):
    """A partial edit to a target segment. An omitted field is left unchanged; a provided `null` clears it (see each field for what clearing means).

    :param translation: New translated text, or null to mark the segment for re-translation., defaults to None
    :type translation: str, optional
    """

    translation: Optional[str] = Field(
        default=None,
        description="New translated text, or null to mark the segment for re-translation.",
    )
