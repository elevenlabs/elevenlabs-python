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
from .withheld import Withheld
from .phone_destination_output import PhoneDestinationOutput
from .phone_dynamic_variable_destination_output import (
    PhoneDynamicVariableDestinationOutput,
)
from .post_dial_digits_static import PostDialDigitsStatic
from .post_dial_digits_dynamic_variable import PostDialDigitsDynamicVariable


# fernMode variant type for a shared-component member of TransferDestination13
class TransferDestination13_Phone(PhoneDestinationOutput):
    type: Literal["phone"] = Field(default="phone")


# fernMode variant type for a shared-component member of TransferDestination13
class TransferDestination13_PhoneDynamicVariable(PhoneDynamicVariableDestinationOutput):
    type: Literal["phone_dynamic_variable"] = Field(default="phone_dynamic_variable")


# Union type for TransferDestination13
# Pydantic selects the member by the value of its "type" field
TransferDestination13 = Annotated[
    Union[TransferDestination13_Phone, TransferDestination13_PhoneDynamicVariable],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of TransferDestination13
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

TransferDestination13_adapter: TypeAdapter[Any] = TypeAdapter(TransferDestination13)


# Union type for PermittedTwilioColdBlindTransferConfigTransferDestination
# Pydantic will attempt to validate against each type in order
PermittedTwilioColdBlindTransferConfigTransferDestination = Union[
    PhoneDestinationOutput, PhoneDynamicVariableDestinationOutput, Withheld
]
# TypeAdapter for runtime validation of PermittedTwilioColdBlindTransferConfigTransferDestination
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedTwilioColdBlindTransferConfigTransferDestination_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedTwilioColdBlindTransferConfigTransferDestination)
)


# fernMode variant type for a shared-component member of PostDialDigits13
class PostDialDigits13_Static(PostDialDigitsStatic):
    type: Literal["static"] = Field(default="static")


# fernMode variant type for a shared-component member of PostDialDigits13
class PostDialDigits13_Dynamic(PostDialDigitsDynamicVariable):
    type: Literal["dynamic"] = Field(default="dynamic")


# Union type for PostDialDigits13
# Pydantic selects the member by the value of its "type" field
PostDialDigits13 = Annotated[
    Union[PostDialDigits13_Static, PostDialDigits13_Dynamic],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of PostDialDigits13
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PostDialDigits13_adapter: TypeAdapter[Any] = TypeAdapter(PostDialDigits13)


# Union type for PermittedTwilioColdBlindTransferConfigPostDialDigits
# Pydantic will attempt to validate against each type in order
PermittedTwilioColdBlindTransferConfigPostDialDigits = Union[
    PostDialDigitsStatic, PostDialDigitsDynamicVariable, Withheld
]
# TypeAdapter for runtime validation of PermittedTwilioColdBlindTransferConfigPostDialDigits
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedTwilioColdBlindTransferConfigPostDialDigits_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedTwilioColdBlindTransferConfigPostDialDigits)
)


PermittedTwilioColdBlindTransferConfigType = typing.Union[
    typing.Literal["twilio_cold_blind_transfer"], typing.Any
]


class PermittedTwilioColdBlindTransferConfig(BaseModel):
    """PermittedTwilioColdBlindTransferConfig

    :param transfer_destination: transfer_destination
    :type transfer_destination: PermittedTwilioColdBlindTransferConfigTransferDestination
    :param post_dial_digits: DTMF digits to send after the call connects (e.g. 'ww1234' for an extension). Static or a dynamic variable reference. Use 'w' for a 0.5s pause.
    :type post_dial_digits: PermittedTwilioColdBlindTransferConfigPostDialDigits
    :param type: type
    :type type: PermittedTwilioColdBlindTransferConfigType
    """

    transfer_destination: PermittedTwilioColdBlindTransferConfigTransferDestination
    post_dial_digits: Optional[PermittedTwilioColdBlindTransferConfigPostDialDigits] = (
        Field(
            description="DTMF digits to send after the call connects (e.g. 'ww1234' for an extension). Static or a dynamic variable reference. Use 'w' for a 0.5s pause."
        )
    )
    type: PermittedTwilioColdBlindTransferConfigType = Field(
        default="twilio_cold_blind_transfer"
    )
