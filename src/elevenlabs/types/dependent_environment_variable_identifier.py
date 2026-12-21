from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class DependentEnvironmentVariableIdentifier(BaseModel):
    """DependentEnvironmentVariableIdentifier

    :param id: id
    :type id: str
    :param label: label
    :type label: str
    """

    id: str
    label: str
