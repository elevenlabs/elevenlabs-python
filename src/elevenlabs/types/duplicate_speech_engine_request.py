from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class DuplicateSpeechEngineRequest(BaseModel):
    """DuplicateSpeechEngineRequest

    :param name: Name for the duplicated speech engine. Defaults to the source name., defaults to None
    :type name: str, optional
    """

    name: Optional[str] = Field(
        default=None,
        description="Name for the duplicated speech engine. Defaults to the source name.",
    )
