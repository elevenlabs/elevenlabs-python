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
from .booking_detail_row import BookingDetailRow
from .text_block import TextBlock
from .placeholder_block import PlaceholderBlock


# fernMode variant type for a shared-component member of ResellerWelcomeCopySubjectItem
class ResellerWelcomeCopySubjectItem_Text(TextBlock):
    type: Literal["text"] = Field(default="text")


# fernMode variant type for a shared-component member of ResellerWelcomeCopySubjectItem
class ResellerWelcomeCopySubjectItem_Placeholder(PlaceholderBlock):
    type: Literal["placeholder"] = Field(default="placeholder")


# Union type for ResellerWelcomeCopySubjectItem
# Pydantic selects the member by the value of its "type" field
ResellerWelcomeCopySubjectItem = Annotated[
    Union[
        ResellerWelcomeCopySubjectItem_Text, ResellerWelcomeCopySubjectItem_Placeholder
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of ResellerWelcomeCopySubjectItem
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

ResellerWelcomeCopySubjectItem_adapter: TypeAdapter[Any] = TypeAdapter(
    ResellerWelcomeCopySubjectItem
)


# fernMode variant type for a shared-component member of ResellerWelcomeCopyHeadingItem
class ResellerWelcomeCopyHeadingItem_Text(TextBlock):
    type: Literal["text"] = Field(default="text")


# fernMode variant type for a shared-component member of ResellerWelcomeCopyHeadingItem
class ResellerWelcomeCopyHeadingItem_Placeholder(PlaceholderBlock):
    type: Literal["placeholder"] = Field(default="placeholder")


# Union type for ResellerWelcomeCopyHeadingItem
# Pydantic selects the member by the value of its "type" field
ResellerWelcomeCopyHeadingItem = Annotated[
    Union[
        ResellerWelcomeCopyHeadingItem_Text, ResellerWelcomeCopyHeadingItem_Placeholder
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of ResellerWelcomeCopyHeadingItem
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

ResellerWelcomeCopyHeadingItem_adapter: TypeAdapter[Any] = TypeAdapter(
    ResellerWelcomeCopyHeadingItem
)


# fernMode variant type for a shared-component member of ResellerWelcomeCopyGreetingItem
class ResellerWelcomeCopyGreetingItem_Text(TextBlock):
    type: Literal["text"] = Field(default="text")


# fernMode variant type for a shared-component member of ResellerWelcomeCopyGreetingItem
class ResellerWelcomeCopyGreetingItem_Placeholder(PlaceholderBlock):
    type: Literal["placeholder"] = Field(default="placeholder")


# Union type for ResellerWelcomeCopyGreetingItem
# Pydantic selects the member by the value of its "type" field
ResellerWelcomeCopyGreetingItem = Annotated[
    Union[
        ResellerWelcomeCopyGreetingItem_Text,
        ResellerWelcomeCopyGreetingItem_Placeholder,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of ResellerWelcomeCopyGreetingItem
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

ResellerWelcomeCopyGreetingItem_adapter: TypeAdapter[Any] = TypeAdapter(
    ResellerWelcomeCopyGreetingItem
)


# fernMode variant type for a shared-component member of ResellerWelcomeCopyIntroItem
class ResellerWelcomeCopyIntroItem_Text(TextBlock):
    type: Literal["text"] = Field(default="text")


# fernMode variant type for a shared-component member of ResellerWelcomeCopyIntroItem
class ResellerWelcomeCopyIntroItem_Placeholder(PlaceholderBlock):
    type: Literal["placeholder"] = Field(default="placeholder")


# Union type for ResellerWelcomeCopyIntroItem
# Pydantic selects the member by the value of its "type" field
ResellerWelcomeCopyIntroItem = Annotated[
    Union[ResellerWelcomeCopyIntroItem_Text, ResellerWelcomeCopyIntroItem_Placeholder],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of ResellerWelcomeCopyIntroItem
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

ResellerWelcomeCopyIntroItem_adapter: TypeAdapter[Any] = TypeAdapter(
    ResellerWelcomeCopyIntroItem
)


# fernMode variant type for a shared-component member of ResellerWelcomeCopyBodyItem
class ResellerWelcomeCopyBodyItem_Text(TextBlock):
    type: Literal["text"] = Field(default="text")


# fernMode variant type for a shared-component member of ResellerWelcomeCopyBodyItem
class ResellerWelcomeCopyBodyItem_Placeholder(PlaceholderBlock):
    type: Literal["placeholder"] = Field(default="placeholder")


# Union type for ResellerWelcomeCopyBodyItem
# Pydantic selects the member by the value of its "type" field
ResellerWelcomeCopyBodyItem = Annotated[
    Union[ResellerWelcomeCopyBodyItem_Text, ResellerWelcomeCopyBodyItem_Placeholder],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of ResellerWelcomeCopyBodyItem
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

ResellerWelcomeCopyBodyItem_adapter: TypeAdapter[Any] = TypeAdapter(
    ResellerWelcomeCopyBodyItem
)


# fernMode variant type for a shared-component member of ResellerWelcomeCopyCtaLabelItem
class ResellerWelcomeCopyCtaLabelItem_Text(TextBlock):
    type: Literal["text"] = Field(default="text")


# fernMode variant type for a shared-component member of ResellerWelcomeCopyCtaLabelItem
class ResellerWelcomeCopyCtaLabelItem_Placeholder(PlaceholderBlock):
    type: Literal["placeholder"] = Field(default="placeholder")


# Union type for ResellerWelcomeCopyCtaLabelItem
# Pydantic selects the member by the value of its "type" field
ResellerWelcomeCopyCtaLabelItem = Annotated[
    Union[
        ResellerWelcomeCopyCtaLabelItem_Text,
        ResellerWelcomeCopyCtaLabelItem_Placeholder,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of ResellerWelcomeCopyCtaLabelItem
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

ResellerWelcomeCopyCtaLabelItem_adapter: TypeAdapter[Any] = TypeAdapter(
    ResellerWelcomeCopyCtaLabelItem
)


# fernMode variant type for a shared-component member of ResellerWelcomeCopyClosingItem
class ResellerWelcomeCopyClosingItem_Text(TextBlock):
    type: Literal["text"] = Field(default="text")


# fernMode variant type for a shared-component member of ResellerWelcomeCopyClosingItem
class ResellerWelcomeCopyClosingItem_Placeholder(PlaceholderBlock):
    type: Literal["placeholder"] = Field(default="placeholder")


# Union type for ResellerWelcomeCopyClosingItem
# Pydantic selects the member by the value of its "type" field
ResellerWelcomeCopyClosingItem = Annotated[
    Union[
        ResellerWelcomeCopyClosingItem_Text, ResellerWelcomeCopyClosingItem_Placeholder
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of ResellerWelcomeCopyClosingItem
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

ResellerWelcomeCopyClosingItem_adapter: TypeAdapter[Any] = TypeAdapter(
    ResellerWelcomeCopyClosingItem
)


class ResellerWelcomeCopy(BaseModel):
    """ResellerWelcomeCopy

    :param details_table: details_table, defaults to None
    :type details_table: List[BookingDetailRow], optional
    :param subject: subject, defaults to None
    :type subject: List[ResellerWelcomeCopySubjectItem], optional
    :param heading: heading, defaults to None
    :type heading: List[ResellerWelcomeCopyHeadingItem], optional
    :param greeting: greeting, defaults to None
    :type greeting: List[ResellerWelcomeCopyGreetingItem], optional
    :param intro: intro, defaults to None
    :type intro: List[ResellerWelcomeCopyIntroItem], optional
    :param body: body, defaults to None
    :type body: List[ResellerWelcomeCopyBodyItem], optional
    :param cta_label: cta_label, defaults to None
    :type cta_label: List[ResellerWelcomeCopyCtaLabelItem], optional
    :param closing: closing, defaults to None
    :type closing: List[ResellerWelcomeCopyClosingItem], optional
    """

    details_table: Optional[List[BookingDetailRow]] = Field(default=None)
    subject: Optional[List[ResellerWelcomeCopySubjectItem]] = Field(default=None)
    heading: Optional[List[ResellerWelcomeCopyHeadingItem]] = Field(default=None)
    greeting: Optional[List[ResellerWelcomeCopyGreetingItem]] = Field(default=None)
    intro: Optional[List[ResellerWelcomeCopyIntroItem]] = Field(default=None)
    body: Optional[List[ResellerWelcomeCopyBodyItem]] = Field(default=None)
    cta_label: Optional[List[ResellerWelcomeCopyCtaLabelItem]] = Field(default=None)
    closing: Optional[List[ResellerWelcomeCopyClosingItem]] = Field(default=None)
