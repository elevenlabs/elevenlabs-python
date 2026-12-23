from __future__ import annotations
import typing
from typing import Union
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Literal
from .utils.base_model import BaseModel
from .base_64_file_source import Base64FileSource
from .file_id_source import FileIdSource

FileContentPartType = typing.Union[typing.Literal["file"], typing.Any]


# fernMode variant type for a shared-component member of FileContentPartSource
class FileContentPartSource_Base64(Base64FileSource):
    type: Literal["base64"] = Field(default="base64")


# fernMode variant type for a shared-component member of FileContentPartSource
class FileContentPartSource_FileId(FileIdSource):
    type: Literal["file_id"] = Field(default="file_id")


# Union type for FileContentPartSource
# Pydantic selects the member by the value of its "type" field
FileContentPartSource = Annotated[
    Union[FileContentPartSource_Base64, FileContentPartSource_FileId],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of FileContentPartSource
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

FileContentPartSource_adapter: TypeAdapter[Any] = TypeAdapter(FileContentPartSource)


class FileContentPart(BaseModel):
    """FileContentPart

    :param type: type
    :type type: FileContentPartType
    :param source: source
    :type source: FileContentPartSource
    """

    type: FileContentPartType = Field(default="file")
    source: FileContentPartSource
