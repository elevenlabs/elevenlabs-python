from __future__ import annotations
import typing
from typing import Union
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Literal
from .utils.base_model import BaseModel
from .text_content_part import TextContentPart
from .file_content_part import FileContentPart

UserMessageInputItemType = typing.Union[typing.Literal["user_message"], typing.Any]


# fernMode variant type for a shared-component member of UserMessageInputItemContentItem
class UserMessageInputItemContentItem_Text(TextContentPart):
    type: Literal["text"] = Field(default="text")


# fernMode variant type for a shared-component member of UserMessageInputItemContentItem
class UserMessageInputItemContentItem_File(FileContentPart):
    type: Literal["file"] = Field(default="file")


# Union type for UserMessageInputItemContentItem
# Pydantic selects the member by the value of its "type" field
UserMessageInputItemContentItem = Annotated[
    Union[UserMessageInputItemContentItem_Text, UserMessageInputItemContentItem_File],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of UserMessageInputItemContentItem
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

UserMessageInputItemContentItem_adapter: TypeAdapter[Any] = TypeAdapter(
    UserMessageInputItemContentItem
)


class UserMessageInputItem(BaseModel):
    """UserMessageInputItem

    :param type: type
    :type type: UserMessageInputItemType
    :param content: The parts of the message: at most one text part and up to 5 file parts.
    :type content: List[UserMessageInputItemContentItem]
    """

    type: UserMessageInputItemType = Field(default="user_message")
    content: List[UserMessageInputItemContentItem] = Field(
        description="The parts of the message: at most one text part and up to 5 file parts."
    )
