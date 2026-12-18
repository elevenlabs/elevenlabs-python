from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

FileIdSourceType = typing.Union[typing.Literal["file_id"], typing.Any]


class FileIdSource(BaseModel):
    """FileIdSource

    :param type: type
    :type type: FileIdSourceType
    :param file_id: The ID that `POST /v1/convai/conversations/{conversation_id}/files` returned for this conversation.
    :type file_id: str
    """

    type: FileIdSourceType = Field(default="file_id")
    file_id: str = Field(
        description="The ID that `POST /v1/convai/conversations/{conversation_id}/files` returned for this conversation."
    )
