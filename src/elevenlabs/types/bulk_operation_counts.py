from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class BulkOperationCounts(BaseModel):
    """BulkOperationCounts

    :param total: total
    :type total: int
    :param succeeded: succeeded
    :type succeeded: int
    :param failed: failed
    :type failed: int
    :param pending: pending
    :type pending: int
    """

    total: int
    succeeded: int
    failed: int
    pending: int
