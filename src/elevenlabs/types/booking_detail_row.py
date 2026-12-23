from __future__ import annotations
from typing import Union
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Literal
from .utils.base_model import BaseModel
from .text_block import TextBlock
from .placeholder_block import PlaceholderBlock


# fernMode variant type for a shared-component member of BookingDetailRowLabelItem
class BookingDetailRowLabelItem_Text(TextBlock):
    type: Literal["text"] = Field(default="text")


# fernMode variant type for a shared-component member of BookingDetailRowLabelItem
class BookingDetailRowLabelItem_Placeholder(PlaceholderBlock):
    type: Literal["placeholder"] = Field(default="placeholder")


# Union type for BookingDetailRowLabelItem
# Pydantic selects the member by the value of its "type" field
BookingDetailRowLabelItem = Annotated[
    Union[BookingDetailRowLabelItem_Text, BookingDetailRowLabelItem_Placeholder],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of BookingDetailRowLabelItem
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

BookingDetailRowLabelItem_adapter: TypeAdapter[Any] = TypeAdapter(
    BookingDetailRowLabelItem
)


# fernMode variant type for a shared-component member of BookingDetailRowValueItem
class BookingDetailRowValueItem_Text(TextBlock):
    type: Literal["text"] = Field(default="text")


# fernMode variant type for a shared-component member of BookingDetailRowValueItem
class BookingDetailRowValueItem_Placeholder(PlaceholderBlock):
    type: Literal["placeholder"] = Field(default="placeholder")


# Union type for BookingDetailRowValueItem
# Pydantic selects the member by the value of its "type" field
BookingDetailRowValueItem = Annotated[
    Union[BookingDetailRowValueItem_Text, BookingDetailRowValueItem_Placeholder],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of BookingDetailRowValueItem
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

BookingDetailRowValueItem_adapter: TypeAdapter[Any] = TypeAdapter(
    BookingDetailRowValueItem
)


class BookingDetailRow(BaseModel):
    """A row in the booking details table (label + value, both block lists).

    :param label: label, defaults to None
    :type label: List[BookingDetailRowLabelItem], optional
    :param value: value, defaults to None
    :type value: List[BookingDetailRowValueItem], optional
    """

    label: Optional[List[BookingDetailRowLabelItem]] = Field(default=None)
    value: Optional[List[BookingDetailRowValueItem]] = Field(default=None)
