from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class AgentResponseAttachment(BaseModel):
    """AgentResponseAttachment

    :param url: url
    :type url: str
    :param name: name
    :type name: str
    :param mime_type: mime_type, defaults to None
    :type mime_type: str, optional
    """

    url: str
    name: str
    mime_type: Optional[str] = Field(default=None)
