from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .file_input_mime_type import FileInputMimeType

Base64FileSourceType = typing.Union[typing.Literal["base64"], typing.Any]


class Base64FileSource(BaseModel):
    """Base64FileSource

    :param type: type
    :type type: Base64FileSourceType
    :param filename: The name of the file, with its extension.
    :type filename: str
    :param media_type: media_type
    :type media_type: FileInputMimeType
    :param data: The content of the file, base64-encoded.
    :type data: str
    """

    type: Base64FileSourceType = Field(default="base64")
    filename: str = Field(description="The name of the file, with its extension.")
    media_type: FileInputMimeType
    data: str = Field(description="The content of the file, base64-encoded.")
