from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class AddIssueCommentRequestModel(BaseModel):
    """AddIssueCommentRequestModel

    :param comment: A comment discussing how to resolve the agent issue.
    :type comment: str
    """

    comment: str = Field(
        description="A comment discussing how to resolve the agent issue."
    )
