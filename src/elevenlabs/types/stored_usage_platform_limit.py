from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class StoredUsagePlatformLimit(BaseModel):
    """Platform limit with usage stored in Firestore. Example: credit usage tracked in Firestore.

    :param limit: limit, defaults to None
    :type limit: int, optional
    :param usage: Current usage, defaults to None
    :type usage: int, optional
    """

    limit: Optional[int] = Field(default=None)
    usage: Optional[int] = Field(default=None, description="Current usage")
