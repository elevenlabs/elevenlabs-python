from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class SyncSlackRequestersResponse(BaseModel):
    """SyncSlackRequestersResponse

    :param created_count: created_count
    :type created_count: int
    :param existing_count: existing_count
    :type existing_count: int
    :param skipped_count: skipped_count
    :type skipped_count: int
    """

    created_count: int
    existing_count: int
    skipped_count: int
