from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class ExportUserMemoryRequestModel(BaseModel):
    """ExportUserMemoryRequestModel

    :param user_id: ID of the end user whose memory the agent is to export. Find it from the `user_id` your conversation initiation data sent with Find Agents User By Identity.
    :type user_id: str
    """

    user_id: str = Field(
        description="ID of the end user whose memory the agent is to export. Find it from the `user_id` your conversation initiation data sent with Find Agents User By Identity."
    )
