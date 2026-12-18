from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

LanguageDetectionToolConfigSystemToolType = typing.Union[
    typing.Literal["language_detection"], typing.Any
]


class LanguageDetectionToolConfig(BaseModel):
    """LanguageDetectionToolConfig

    :param system_tool_type: system_tool_type, defaults to None
    :type system_tool_type: LanguageDetectionToolConfigSystemToolType, optional
    :param only_at_conversation_start: If no language switch happens in the first 2 user turns, later attempts fail and the conversation stays in the current language. If the language switches during those turns, later switching stays available. Enable to reduce the possibility of false switching., defaults to None
    :type only_at_conversation_start: bool, optional
    """

    system_tool_type: Optional[LanguageDetectionToolConfigSystemToolType] = Field(
        default=None
    )
    only_at_conversation_start: Optional[bool] = Field(
        default=None,
        description="If no language switch happens in the first 2 user turns, later attempts fail and the conversation stays in the current language. If the language switches during those turns, later switching stays available. Enable to reduce the possibility of false switching.",
    )
