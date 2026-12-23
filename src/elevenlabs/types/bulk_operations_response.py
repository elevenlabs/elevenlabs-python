from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .bulk_operation_summary import BulkOperationSummary


class BulkOperationsResponse(BaseModel):
    """BulkOperationsResponse

    :param bulk_operations: bulk_operations
    :type bulk_operations: List[BulkOperationSummary]
    :param next_cursor: next_cursor, defaults to None
    :type next_cursor: str, optional
    :param has_more: has_more, defaults to None
    :type has_more: bool, optional
    """

    bulk_operations: List[BulkOperationSummary]
    next_cursor: Optional[str] = Field(default=None)
    has_more: Optional[bool] = Field(default=None)
