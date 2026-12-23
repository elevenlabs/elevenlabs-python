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


# fernMode variant type for a shared-component member of ResellerWelcomeCopyRequestSubjectItem
class ResellerWelcomeCopyRequestSubjectItem_Text(TextBlock):
    type: Literal["text"] = Field(default="text")


# fernMode variant type for a shared-component member of ResellerWelcomeCopyRequestSubjectItem
class ResellerWelcomeCopyRequestSubjectItem_Placeholder(PlaceholderBlock):
    type: Literal["placeholder"] = Field(default="placeholder")


# Union type for ResellerWelcomeCopyRequestSubjectItem
# Pydantic selects the member by the value of its "type" field
ResellerWelcomeCopyRequestSubjectItem = Annotated[
    Union[
        ResellerWelcomeCopyRequestSubjectItem_Text,
        ResellerWelcomeCopyRequestSubjectItem_Placeholder,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of ResellerWelcomeCopyRequestSubjectItem
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

ResellerWelcomeCopyRequestSubjectItem_adapter: TypeAdapter[Any] = TypeAdapter(
    ResellerWelcomeCopyRequestSubjectItem
)


# fernMode variant type for a shared-component member of ResellerWelcomeCopyRequestHeadingItem
class ResellerWelcomeCopyRequestHeadingItem_Text(TextBlock):
    type: Literal["text"] = Field(default="text")


# fernMode variant type for a shared-component member of ResellerWelcomeCopyRequestHeadingItem
class ResellerWelcomeCopyRequestHeadingItem_Placeholder(PlaceholderBlock):
    type: Literal["placeholder"] = Field(default="placeholder")


# Union type for ResellerWelcomeCopyRequestHeadingItem
# Pydantic selects the member by the value of its "type" field
ResellerWelcomeCopyRequestHeadingItem = Annotated[
    Union[
        ResellerWelcomeCopyRequestHeadingItem_Text,
        ResellerWelcomeCopyRequestHeadingItem_Placeholder,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of ResellerWelcomeCopyRequestHeadingItem
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

ResellerWelcomeCopyRequestHeadingItem_adapter: TypeAdapter[Any] = TypeAdapter(
    ResellerWelcomeCopyRequestHeadingItem
)


# fernMode variant type for a shared-component member of ResellerWelcomeCopyRequestGreetingItem
class ResellerWelcomeCopyRequestGreetingItem_Text(TextBlock):
    type: Literal["text"] = Field(default="text")


# fernMode variant type for a shared-component member of ResellerWelcomeCopyRequestGreetingItem
class ResellerWelcomeCopyRequestGreetingItem_Placeholder(PlaceholderBlock):
    type: Literal["placeholder"] = Field(default="placeholder")


# Union type for ResellerWelcomeCopyRequestGreetingItem
# Pydantic selects the member by the value of its "type" field
ResellerWelcomeCopyRequestGreetingItem = Annotated[
    Union[
        ResellerWelcomeCopyRequestGreetingItem_Text,
        ResellerWelcomeCopyRequestGreetingItem_Placeholder,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of ResellerWelcomeCopyRequestGreetingItem
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

ResellerWelcomeCopyRequestGreetingItem_adapter: TypeAdapter[Any] = TypeAdapter(
    ResellerWelcomeCopyRequestGreetingItem
)


# fernMode variant type for a shared-component member of ResellerWelcomeCopyRequestIntroItem
class ResellerWelcomeCopyRequestIntroItem_Text(TextBlock):
    type: Literal["text"] = Field(default="text")


# fernMode variant type for a shared-component member of ResellerWelcomeCopyRequestIntroItem
class ResellerWelcomeCopyRequestIntroItem_Placeholder(PlaceholderBlock):
    type: Literal["placeholder"] = Field(default="placeholder")


# Union type for ResellerWelcomeCopyRequestIntroItem
# Pydantic selects the member by the value of its "type" field
ResellerWelcomeCopyRequestIntroItem = Annotated[
    Union[
        ResellerWelcomeCopyRequestIntroItem_Text,
        ResellerWelcomeCopyRequestIntroItem_Placeholder,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of ResellerWelcomeCopyRequestIntroItem
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

ResellerWelcomeCopyRequestIntroItem_adapter: TypeAdapter[Any] = TypeAdapter(
    ResellerWelcomeCopyRequestIntroItem
)


# fernMode variant type for a shared-component member of ResellerWelcomeCopyRequestBodyItem
class ResellerWelcomeCopyRequestBodyItem_Text(TextBlock):
    type: Literal["text"] = Field(default="text")


# fernMode variant type for a shared-component member of ResellerWelcomeCopyRequestBodyItem
class ResellerWelcomeCopyRequestBodyItem_Placeholder(PlaceholderBlock):
    type: Literal["placeholder"] = Field(default="placeholder")


# Union type for ResellerWelcomeCopyRequestBodyItem
# Pydantic selects the member by the value of its "type" field
ResellerWelcomeCopyRequestBodyItem = Annotated[
    Union[
        ResellerWelcomeCopyRequestBodyItem_Text,
        ResellerWelcomeCopyRequestBodyItem_Placeholder,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of ResellerWelcomeCopyRequestBodyItem
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

ResellerWelcomeCopyRequestBodyItem_adapter: TypeAdapter[Any] = TypeAdapter(
    ResellerWelcomeCopyRequestBodyItem
)


# fernMode variant type for a shared-component member of ResellerWelcomeCopyRequestCtaLabelItem
class ResellerWelcomeCopyRequestCtaLabelItem_Text(TextBlock):
    type: Literal["text"] = Field(default="text")


# fernMode variant type for a shared-component member of ResellerWelcomeCopyRequestCtaLabelItem
class ResellerWelcomeCopyRequestCtaLabelItem_Placeholder(PlaceholderBlock):
    type: Literal["placeholder"] = Field(default="placeholder")


# Union type for ResellerWelcomeCopyRequestCtaLabelItem
# Pydantic selects the member by the value of its "type" field
ResellerWelcomeCopyRequestCtaLabelItem = Annotated[
    Union[
        ResellerWelcomeCopyRequestCtaLabelItem_Text,
        ResellerWelcomeCopyRequestCtaLabelItem_Placeholder,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of ResellerWelcomeCopyRequestCtaLabelItem
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

ResellerWelcomeCopyRequestCtaLabelItem_adapter: TypeAdapter[Any] = TypeAdapter(
    ResellerWelcomeCopyRequestCtaLabelItem
)


# fernMode variant type for a shared-component member of ResellerWelcomeCopyRequestClosingItem
class ResellerWelcomeCopyRequestClosingItem_Text(TextBlock):
    type: Literal["text"] = Field(default="text")


# fernMode variant type for a shared-component member of ResellerWelcomeCopyRequestClosingItem
class ResellerWelcomeCopyRequestClosingItem_Placeholder(PlaceholderBlock):
    type: Literal["placeholder"] = Field(default="placeholder")


# Union type for ResellerWelcomeCopyRequestClosingItem
# Pydantic selects the member by the value of its "type" field
ResellerWelcomeCopyRequestClosingItem = Annotated[
    Union[
        ResellerWelcomeCopyRequestClosingItem_Text,
        ResellerWelcomeCopyRequestClosingItem_Placeholder,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of ResellerWelcomeCopyRequestClosingItem
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

ResellerWelcomeCopyRequestClosingItem_adapter: TypeAdapter[Any] = TypeAdapter(
    ResellerWelcomeCopyRequestClosingItem
)


class ResellerWelcomeCopyRequest(BaseModel):
    """A partner's welcome copy; subject, heading and button label cannot be blank.

    :param details_table: details_table, defaults to None
    :type details_table: List[BookingDetailRow], optional
    :param subject: subject, defaults to None
    :type subject: List[ResellerWelcomeCopyRequestSubjectItem], optional
    :param heading: heading, defaults to None
    :type heading: List[ResellerWelcomeCopyRequestHeadingItem], optional
    :param greeting: greeting, defaults to None
    :type greeting: List[ResellerWelcomeCopyRequestGreetingItem], optional
    :param intro: intro, defaults to None
    :type intro: List[ResellerWelcomeCopyRequestIntroItem], optional
    :param body: body, defaults to None
    :type body: List[ResellerWelcomeCopyRequestBodyItem], optional
    :param cta_label: cta_label, defaults to None
    :type cta_label: List[ResellerWelcomeCopyRequestCtaLabelItem], optional
    :param closing: closing, defaults to None
    :type closing: List[ResellerWelcomeCopyRequestClosingItem], optional
    """

    details_table: Optional[List[BookingDetailRow]] = Field(default=None)
    subject: Optional[List[ResellerWelcomeCopyRequestSubjectItem]] = Field(default=None)
    heading: Optional[List[ResellerWelcomeCopyRequestHeadingItem]] = Field(default=None)
    greeting: Optional[List[ResellerWelcomeCopyRequestGreetingItem]] = Field(
        default=None
    )
    intro: Optional[List[ResellerWelcomeCopyRequestIntroItem]] = Field(default=None)
    body: Optional[List[ResellerWelcomeCopyRequestBodyItem]] = Field(default=None)
    cta_label: Optional[List[ResellerWelcomeCopyRequestCtaLabelItem]] = Field(
        default=None
    )
    closing: Optional[List[ResellerWelcomeCopyRequestClosingItem]] = Field(default=None)
