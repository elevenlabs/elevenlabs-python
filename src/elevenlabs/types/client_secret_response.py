from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .open_ai_session_config_output import OpenAiSessionConfigOutput


class ClientSecretResponse(BaseModel):
    """ClientSecretResponse

    :param value: value
    :type value: str
    :param expires_at: expires_at
    :type expires_at: int
    :param session: session, defaults to None
    :type session: OpenAiSessionConfigOutput, optional
    """

    value: str
    expires_at: int
    session: Optional[OpenAiSessionConfigOutput] = Field(default=None)
