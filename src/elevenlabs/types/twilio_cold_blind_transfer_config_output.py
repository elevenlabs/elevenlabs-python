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
from .phone_destination_output import PhoneDestinationOutput
from .phone_dynamic_variable_destination_output import (
    PhoneDynamicVariableDestinationOutput,
)
from .post_dial_digits_static import PostDialDigitsStatic
from .post_dial_digits_dynamic_variable import PostDialDigitsDynamicVariable


# fernMode variant type for a shared-component member of TwilioColdBlindTransferConfigOutputTransferDestination
class TwilioColdBlindTransferConfigOutputTransferDestination_Phone(
    PhoneDestinationOutput
):
    type: Literal["phone"] = Field(default="phone")


# fernMode variant type for a shared-component member of TwilioColdBlindTransferConfigOutputTransferDestination
class TwilioColdBlindTransferConfigOutputTransferDestination_PhoneDynamicVariable(
    PhoneDynamicVariableDestinationOutput
):
    type: Literal["phone_dynamic_variable"] = Field(default="phone_dynamic_variable")


# Union type for TwilioColdBlindTransferConfigOutputTransferDestination
# Pydantic selects the member by the value of its "type" field
TwilioColdBlindTransferConfigOutputTransferDestination = Annotated[
    Union[
        TwilioColdBlindTransferConfigOutputTransferDestination_Phone,
        TwilioColdBlindTransferConfigOutputTransferDestination_PhoneDynamicVariable,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of TwilioColdBlindTransferConfigOutputTransferDestination
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

TwilioColdBlindTransferConfigOutputTransferDestination_adapter: TypeAdapter[Any] = (
    TypeAdapter(TwilioColdBlindTransferConfigOutputTransferDestination)
)


# fernMode variant type for a shared-component member of TwilioColdBlindTransferConfigOutputPostDialDigits
class TwilioColdBlindTransferConfigOutputPostDialDigits_Static(PostDialDigitsStatic):
    type: Literal["static"] = Field(default="static")


# fernMode variant type for a shared-component member of TwilioColdBlindTransferConfigOutputPostDialDigits
class TwilioColdBlindTransferConfigOutputPostDialDigits_Dynamic(
    PostDialDigitsDynamicVariable
):
    type: Literal["dynamic"] = Field(default="dynamic")


# Union type for TwilioColdBlindTransferConfigOutputPostDialDigits
# Pydantic selects the member by the value of its "type" field
TwilioColdBlindTransferConfigOutputPostDialDigits = Annotated[
    Union[
        TwilioColdBlindTransferConfigOutputPostDialDigits_Static,
        TwilioColdBlindTransferConfigOutputPostDialDigits_Dynamic,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of TwilioColdBlindTransferConfigOutputPostDialDigits
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

TwilioColdBlindTransferConfigOutputPostDialDigits_adapter: TypeAdapter[Any] = (
    TypeAdapter(TwilioColdBlindTransferConfigOutputPostDialDigits)
)


TwilioColdBlindTransferConfigOutputType = typing.Union[
    typing.Literal["twilio_cold_blind_transfer"], typing.Any
]


class TwilioColdBlindTransferConfigOutput(BaseModel):
    """TwilioColdBlindTransferConfigOutput

    :param transfer_destination: transfer_destination
    :type transfer_destination: TwilioColdBlindTransferConfigOutputTransferDestination
    :param post_dial_digits: DTMF digits to send after the call connects (e.g. 'ww1234' for an extension). Static or a dynamic variable reference. Use 'w' for a 0.5s pause.
    :type post_dial_digits: TwilioColdBlindTransferConfigOutputPostDialDigits
    :param type: type
    :type type: TwilioColdBlindTransferConfigOutputType
    """

    transfer_destination: TwilioColdBlindTransferConfigOutputTransferDestination
    post_dial_digits: Optional[TwilioColdBlindTransferConfigOutputPostDialDigits] = (
        Field(
            description="DTMF digits to send after the call connects (e.g. 'ww1234' for an extension). Static or a dynamic variable reference. Use 'w' for a 0.5s pause."
        )
    )
    type: TwilioColdBlindTransferConfigOutputType = Field(
        default="twilio_cold_blind_transfer"
    )
