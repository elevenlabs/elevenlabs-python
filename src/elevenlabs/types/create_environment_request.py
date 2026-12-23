from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class CreateEnvironmentRequest(BaseModel):
    """CreateEnvironmentRequest

    :param name: Unique name of the environment, e.g. 'staging'.
    :type name: str
    """

    name: str = Field(description="Unique name of the environment, e.g. 'staging'.")
