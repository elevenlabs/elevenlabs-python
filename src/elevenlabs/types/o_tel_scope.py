from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class OTelScope(BaseModel):
    """OTelScope

    :param name: name
    :type name: str
    :param version: version
    :type version: str
    """

    name: str
    version: str
