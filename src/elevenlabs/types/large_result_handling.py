from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class LargeResultHandling(BaseModel):
    """LargeResultHandling

    :param enabled: enabled
    :type enabled: bool
    :param max_text_result_length: Results longer than this many characters reach the agent in text conversations as a preview it can read from; if not set, the default for the model is used., defaults to None
    :type max_text_result_length: int, optional
    :param max_voice_result_length: Results longer than this many characters reach the agent in voice conversations as a preview it can read from; if not set, the default for the model is used., defaults to None
    :type max_voice_result_length: int, optional
    """

    enabled: bool
    max_text_result_length: Optional[int] = Field(
        default=None,
        description="Results longer than this many characters reach the agent in text conversations as a preview it can read from; if not set, the default for the model is used.",
    )
    max_voice_result_length: Optional[int] = Field(
        default=None,
        description="Results longer than this many characters reach the agent in voice conversations as a preview it can read from; if not set, the default for the model is used.",
    )
