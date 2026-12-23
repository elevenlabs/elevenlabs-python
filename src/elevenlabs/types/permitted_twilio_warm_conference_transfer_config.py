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


# fernMode variant type for a shared-component member of TransferDestination12
class TransferDestination12_Phone(PhoneDestinationOutput):
    type: Literal["phone"] = Field(default="phone")


# fernMode variant type for a shared-component member of TransferDestination12
class TransferDestination12_PhoneDynamicVariable(PhoneDynamicVariableDestinationOutput):
    type: Literal["phone_dynamic_variable"] = Field(default="phone_dynamic_variable")


# Union type for TransferDestination12
# Pydantic selects the member by the value of its "type" field
TransferDestination12 = Annotated[
    Union[TransferDestination12_Phone, TransferDestination12_PhoneDynamicVariable],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of TransferDestination12
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

TransferDestination12_adapter: TypeAdapter[Any] = TypeAdapter(TransferDestination12)


# Union type for PermittedTwilioWarmConferenceTransferConfigTransferDestination
# Pydantic will attempt to validate against each type in order
PermittedTwilioWarmConferenceTransferConfigTransferDestination = Union[
    PhoneDestinationOutput, PhoneDynamicVariableDestinationOutput, Withheld
]
# TypeAdapter for runtime validation of PermittedTwilioWarmConferenceTransferConfigTransferDestination
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedTwilioWarmConferenceTransferConfigTransferDestination_adapter: TypeAdapter[
    Any
] = TypeAdapter(PermittedTwilioWarmConferenceTransferConfigTransferDestination)


# fernMode variant type for a shared-component member of PostDialDigits12
class PostDialDigits12_Static(PostDialDigitsStatic):
    type: Literal["static"] = Field(default="static")


# fernMode variant type for a shared-component member of PostDialDigits12
class PostDialDigits12_Dynamic(PostDialDigitsDynamicVariable):
    type: Literal["dynamic"] = Field(default="dynamic")


# Union type for PostDialDigits12
# Pydantic selects the member by the value of its "type" field
PostDialDigits12 = Annotated[
    Union[PostDialDigits12_Static, PostDialDigits12_Dynamic],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of PostDialDigits12
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PostDialDigits12_adapter: TypeAdapter[Any] = TypeAdapter(PostDialDigits12)


# Union type for PermittedTwilioWarmConferenceTransferConfigPostDialDigits
# Pydantic will attempt to validate against each type in order
PermittedTwilioWarmConferenceTransferConfigPostDialDigits = Union[
    PostDialDigitsStatic, PostDialDigitsDynamicVariable, Withheld
]
# TypeAdapter for runtime validation of PermittedTwilioWarmConferenceTransferConfigPostDialDigits
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedTwilioWarmConferenceTransferConfigPostDialDigits_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedTwilioWarmConferenceTransferConfigPostDialDigits)
)


PermittedTwilioWarmConferenceTransferConfigType = typing.Union[
    typing.Literal["twilio_warm_conference_transfer"], typing.Any
]


class PermittedTwilioWarmConferenceTransferConfig(BaseModel):
    """PermittedTwilioWarmConferenceTransferConfig

    :param transfer_destination: transfer_destination
    :type transfer_destination: PermittedTwilioWarmConferenceTransferConfigTransferDestination
    :param post_dial_digits: DTMF digits to send after the call connects (e.g. 'ww1234' for an extension). Static or a dynamic variable reference. Use 'w' for a 0.5s pause.
    :type post_dial_digits: PermittedTwilioWarmConferenceTransferConfigPostDialDigits
    :param type: type
    :type type: PermittedTwilioWarmConferenceTransferConfigType
    """

    transfer_destination: PermittedTwilioWarmConferenceTransferConfigTransferDestination
    post_dial_digits: Optional[
        PermittedTwilioWarmConferenceTransferConfigPostDialDigits
    ] = Field(
        description="DTMF digits to send after the call connects (e.g. 'ww1234' for an extension). Static or a dynamic variable reference. Use 'w' for a 0.5s pause."
    )
    type: PermittedTwilioWarmConferenceTransferConfigType = Field(
        default="twilio_warm_conference_transfer"
    )
