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
from .phone_destination_input import PhoneDestinationInput
from .phone_dynamic_variable_destination_input import (
    PhoneDynamicVariableDestinationInput,
)
from .post_dial_digits_static import PostDialDigitsStatic
from .post_dial_digits_dynamic_variable import PostDialDigitsDynamicVariable


# fernMode variant type for a shared-component member of TwilioColdBlindTransferConfigInputTransferDestination
class TwilioColdBlindTransferConfigInputTransferDestination_Phone(
    PhoneDestinationInput
):
    type: Literal["phone"] = Field(default="phone")


# fernMode variant type for a shared-component member of TwilioColdBlindTransferConfigInputTransferDestination
class TwilioColdBlindTransferConfigInputTransferDestination_PhoneDynamicVariable(
    PhoneDynamicVariableDestinationInput
):
    type: Literal["phone_dynamic_variable"] = Field(default="phone_dynamic_variable")


# Union type for TwilioColdBlindTransferConfigInputTransferDestination
# Pydantic selects the member by the value of its "type" field
TwilioColdBlindTransferConfigInputTransferDestination = Annotated[
    Union[
        TwilioColdBlindTransferConfigInputTransferDestination_Phone,
        TwilioColdBlindTransferConfigInputTransferDestination_PhoneDynamicVariable,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of TwilioColdBlindTransferConfigInputTransferDestination
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

TwilioColdBlindTransferConfigInputTransferDestination_adapter: TypeAdapter[Any] = (
    TypeAdapter(TwilioColdBlindTransferConfigInputTransferDestination)
)


# fernMode variant type for a shared-component member of TwilioColdBlindTransferConfigInputPostDialDigits
class TwilioColdBlindTransferConfigInputPostDialDigits_Static(PostDialDigitsStatic):
    type: Literal["static"] = Field(default="static")


# fernMode variant type for a shared-component member of TwilioColdBlindTransferConfigInputPostDialDigits
class TwilioColdBlindTransferConfigInputPostDialDigits_Dynamic(
    PostDialDigitsDynamicVariable
):
    type: Literal["dynamic"] = Field(default="dynamic")


# Union type for TwilioColdBlindTransferConfigInputPostDialDigits
# Pydantic selects the member by the value of its "type" field
TwilioColdBlindTransferConfigInputPostDialDigits = Annotated[
    Union[
        TwilioColdBlindTransferConfigInputPostDialDigits_Static,
        TwilioColdBlindTransferConfigInputPostDialDigits_Dynamic,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of TwilioColdBlindTransferConfigInputPostDialDigits
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

TwilioColdBlindTransferConfigInputPostDialDigits_adapter: TypeAdapter[Any] = (
    TypeAdapter(TwilioColdBlindTransferConfigInputPostDialDigits)
)


TwilioColdBlindTransferConfigInputType = typing.Union[
    typing.Literal["twilio_cold_blind_transfer"], typing.Any
]


class TwilioColdBlindTransferConfigInput(BaseModel):
    """TwilioColdBlindTransferConfigInput

    :param transfer_destination: transfer_destination
    :type transfer_destination: TwilioColdBlindTransferConfigInputTransferDestination
    :param post_dial_digits: DTMF digits to send after the call connects (e.g. 'ww1234' for an extension). Static or a dynamic variable reference. Use 'w' for a 0.5s pause., defaults to None
    :type post_dial_digits: TwilioColdBlindTransferConfigInputPostDialDigits, optional
    :param type: type, defaults to None
    :type type: TwilioColdBlindTransferConfigInputType, optional
    """

    transfer_destination: TwilioColdBlindTransferConfigInputTransferDestination
    post_dial_digits: Optional[TwilioColdBlindTransferConfigInputPostDialDigits] = (
        Field(
            default=None,
            description="DTMF digits to send after the call connects (e.g. 'ww1234' for an extension). Static or a dynamic variable reference. Use 'w' for a 0.5s pause.",
        )
    )
    type: Optional[TwilioColdBlindTransferConfigInputType] = Field(default=None)
