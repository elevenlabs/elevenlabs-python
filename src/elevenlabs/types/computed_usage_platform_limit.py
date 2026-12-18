from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class ComputedUsagePlatformLimit(BaseModel):
    """Platform limit with usage computed externally. Example: PVCs use the count_owned_pro_voices_in_billing_group function to compute the usage.

    :param limit: limit, defaults to None
    :type limit: int, optional
    """

    limit: Optional[int] = Field(default=None)
