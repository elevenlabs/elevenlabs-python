from __future__ import annotations
import typing
from typing import Any

MergeProposalCloseReason = typing.Union[
    typing.Literal["withdrawn", "rejected", "branch_archived"], typing.Any
]
