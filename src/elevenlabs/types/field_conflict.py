from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .conflict_section import ConflictSection


class FieldConflict(BaseModel):
    """FieldConflict

    :param path: Identifier of the conflicting field relative to its section: a dot-path within conversation_config/platform_settings (e.g. `tts.voice_id`), a procedure id, or a workflow path: `nodes.<id>`, `edges.<id>`, or the name of a top-level workflow setting.
    :type path: str
    :param section: section
    :type section: ConflictSection
    :param base_value: Value at the common ancestor (merge base)., defaults to None
    :type base_value: Any, optional
    :param source_value: Value on the source branch tip., defaults to None
    :type source_value: Any, optional
    :param target_value: Value on the target branch tip., defaults to None
    :type target_value: Any, optional
    :param id: Stable identifier of this conflict within a merge., defaults to None
    :type id: str, optional
    :param accepts_custom_value: Whether a resolution of this conflict may use `custom` with a `custom_value` instead of keeping a side., defaults to None
    :type accepts_custom_value: bool, optional
    """

    path: str = Field(
        description="Identifier of the conflicting field relative to its section: a dot-path within conversation_config/platform_settings (e.g. `tts.voice_id`), a procedure id, or a workflow path: `nodes.<id>`, `edges.<id>`, or the name of a top-level workflow setting."
    )
    section: ConflictSection
    base_value: Optional[Any] = Field(
        default=None, description="Value at the common ancestor (merge base)."
    )
    source_value: Optional[Any] = Field(
        default=None, description="Value on the source branch tip."
    )
    target_value: Optional[Any] = Field(
        default=None, description="Value on the target branch tip."
    )
    id: Optional[str] = Field(
        default=None, description="Stable identifier of this conflict within a merge."
    )
    accepts_custom_value: Optional[bool] = Field(
        default=None,
        description="Whether a resolution of this conflict may use `custom` with a `custom_value` instead of keeping a side.",
    )
