from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class GetMemberUsageLimitResponseModel(BaseModel):
    """GetMemberUsageLimitResponseModel

    :param usage_limit: Monthly credit usage limit of the member or service account. Null when no limit is set.
    :type usage_limit: int
    """

    usage_limit: Optional[int] = Field(
        description="Monthly credit usage limit of the member or service account. Null when no limit is set."
    )
