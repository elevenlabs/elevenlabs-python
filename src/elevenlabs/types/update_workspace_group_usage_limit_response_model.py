from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class UpdateWorkspaceGroupUsageLimitResponseModel(BaseModel):
    """UpdateWorkspaceGroupUsageLimitResponseModel

    :param status: The status of the workspace group usage limit update request. If the request was successful, the status will be 'ok'. Otherwise an error message with status 500 will be returned.
    :type status: str
    """

    status: str = Field(
        description="The status of the workspace group usage limit update request. If the request was successful, the status will be 'ok'. Otherwise an error message with status 500 will be returned."
    )
