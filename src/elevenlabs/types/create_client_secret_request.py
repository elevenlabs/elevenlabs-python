from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .open_ai_session_config_input import OpenAiSessionConfigInput
from .expires_after import ExpiresAfter


class CreateClientSecretRequest(BaseModel):
    """CreateClientSecretRequest

    :param session: session, defaults to None
    :type session: OpenAiSessionConfigInput, optional
    :param expires_after: expires_after, defaults to None
    :type expires_after: ExpiresAfter, optional
    """

    session: Optional[OpenAiSessionConfigInput] = Field(default=None)
    expires_after: Optional[ExpiresAfter] = Field(default=None)
