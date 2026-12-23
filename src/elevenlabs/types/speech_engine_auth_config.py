from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class SpeechEngineAuthConfig(BaseModel):
    """SpeechEngineAuthConfig

    :param enable_auth: If true, starting a conversation with the speech engine requires a signed URL or token from an authorized caller, rather than only its ID, defaults to None
    :type enable_auth: bool, optional
    """

    enable_auth: Optional[bool] = Field(
        default=None,
        description="If true, starting a conversation with the speech engine requires a signed URL or token from an authorized caller, rather than only its ID",
    )
