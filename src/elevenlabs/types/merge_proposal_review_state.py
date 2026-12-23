from __future__ import annotations
import typing
from typing import Any

MergeProposalReviewState = typing.Union[
    typing.Literal["approved", "changes_requested"], typing.Any
]
