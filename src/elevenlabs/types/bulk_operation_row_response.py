from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from typing import Dict
from .utils.base_model import BaseModel
from .bulk_row_status import BulkRowStatus
from .bulk_operation_error import BulkOperationError


class BulkOperationRowResponse(BaseModel):
    """BulkOperationRowResponse

    :param row: row
    :type row: int
    :param status: status
    :type status: BulkRowStatus
    :param workspace_id: workspace_id, defaults to None
    :type workspace_id: str, optional
    :param error: error, defaults to None
    :type error: BulkOperationError, optional
    :param result: result, defaults to None
    :type result: Dict[str, Any], optional
    """

    row: int
    status: BulkRowStatus
    workspace_id: Optional[str] = Field(default=None)
    error: Optional[BulkOperationError] = Field(default=None)
    result: Optional[Dict[str, Any]] = Field(default=None)
