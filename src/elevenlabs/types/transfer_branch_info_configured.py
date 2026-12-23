from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

TransferBranchInfoConfiguredBranchReason = typing.Union[
    typing.Literal["configured"], typing.Any
]


class TransferBranchInfoConfigured(BaseModel):
    """TransferBranchInfoConfigured

    :param branch_reason: branch_reason
    :type branch_reason: TransferBranchInfoConfiguredBranchReason
    :param branch_id: branch_id
    :type branch_id: str
    """

    branch_reason: TransferBranchInfoConfiguredBranchReason = Field(
        default="configured"
    )
    branch_id: str
