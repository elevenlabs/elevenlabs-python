from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from typing import Dict
from .utils.base_model import BaseModel


class CreateBulkOperationRequest(BaseModel):
    """CreateBulkOperationRequest

    :param operation: Which bulk operation each row runs.
    :type operation: str
    :param idempotency_key: Client-generated key for this batch. Submitting the same key and rows again returns the batch already started; the same key with other rows gets 400 `idempotency_key_reused`.
    :type idempotency_key: str
    :param rows: Every row is checked before any runs: one invalid row refuses the batch with a 400 listing each row's problem.
    :type rows: List[Dict[str, Any]]
    """

    operation: str = Field(description="Which bulk operation each row runs.")
    idempotency_key: str = Field(
        description="Client-generated key for this batch. Submitting the same key and rows again returns the batch already started; the same key with other rows gets 400 `idempotency_key_reused`."
    )
    rows: List[Dict[str, Any]] = Field(
        description="Every row is checked before any runs: one invalid row refuses the batch with a 400 listing each row's problem."
    )
