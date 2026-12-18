from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class UpdateMemberUsageLimitRequestModel(BaseModel):
    """UpdateMemberUsageLimitRequestModel

    :param usage_limit: Monthly credit usage limit for the member. Set to null to remove the limit.
    :type usage_limit: int
    """

    usage_limit: Optional[int] = Field(
        description="Monthly credit usage limit for the member. Set to null to remove the limit."
    )
