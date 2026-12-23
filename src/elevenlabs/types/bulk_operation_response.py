from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .bulk_operation_status import BulkOperationStatus
from .bulk_operation_error import BulkOperationError
from .bulk_operation_counts import BulkOperationCounts
from .bulk_operation_row_response import BulkOperationRowResponse


class BulkOperationResponse(BaseModel):
    """BulkOperationResponse

    :param batch_id: batch_id
    :type batch_id: str
    :param operation: operation
    :type operation: str
    :param status: status
    :type status: BulkOperationStatus
    :param error: Why the whole batch failed, if it did., defaults to None
    :type error: BulkOperationError, optional
    :param counts: counts
    :type counts: BulkOperationCounts
    :param created_at_unix: created_at_unix
    :type created_at_unix: int
    :param updated_at_unix: updated_at_unix
    :type updated_at_unix: int
    :param completed_at_unix: completed_at_unix, defaults to None
    :type completed_at_unix: int, optional
    :param rows: rows
    :type rows: List[BulkOperationRowResponse]
    """

    batch_id: str
    operation: str
    status: BulkOperationStatus
    error: Optional[BulkOperationError] = Field(
        default=None, description="Why the whole batch failed, if it did."
    )
    counts: BulkOperationCounts
    created_at_unix: int
    updated_at_unix: int
    completed_at_unix: Optional[int] = Field(default=None)
    rows: List[BulkOperationRowResponse]
