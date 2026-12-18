from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class UpdateMemberUsageLimitResponseModel(BaseModel):
    """UpdateMemberUsageLimitResponseModel

    :param status: status
    :type status: str
    """

    status: str
