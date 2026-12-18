from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .environment_response import EnvironmentResponse


class EnvironmentsListResponse(BaseModel):
    """EnvironmentsListResponse

    :param environments: All workspace environments, 'production' first. Variables without a value for an environment fall back to their production value.
    :type environments: List[EnvironmentResponse]
    """

    environments: List[EnvironmentResponse] = Field(
        description="All workspace environments, 'production' first. Variables without a value for an environment fall back to their production value."
    )
