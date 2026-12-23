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


# fernMode variant type for a shared-component member of TwilioWarmConferenceTransferConfigOutputTransferDestination
class TwilioWarmConferenceTransferConfigOutputTransferDestination_Phone(
    PhoneDestinationOutput
):
    type: Literal["phone"] = Field(default="phone")


# fernMode variant type for a shared-component member of TwilioWarmConferenceTransferConfigOutputTransferDestination
class TwilioWarmConferenceTransferConfigOutputTransferDestination_PhoneDynamicVariable(
    PhoneDynamicVariableDestinationOutput
):
    type: Literal["phone_dynamic_variable"] = Field(default="phone_dynamic_variable")


# Union type for TwilioWarmConferenceTransferConfigOutputTransferDestination
# Pydantic selects the member by the value of its "type" field
TwilioWarmConferenceTransferConfigOutputTransferDestination = Annotated[
    Union[
        TwilioWarmConferenceTransferConfigOutputTransferDestination_Phone,
        TwilioWarmConferenceTransferConfigOutputTransferDestination_PhoneDynamicVariable,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of TwilioWarmConferenceTransferConfigOutputTransferDestination
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

TwilioWarmConferenceTransferConfigOutputTransferDestination_adapter: TypeAdapter[
    Any
] = TypeAdapter(TwilioWarmConferenceTransferConfigOutputTransferDestination)


# fernMode variant type for a shared-component member of TwilioWarmConferenceTransferConfigOutputPostDialDigits
class TwilioWarmConferenceTransferConfigOutputPostDialDigits_Static(
    PostDialDigitsStatic
):
    type: Literal["static"] = Field(default="static")


# fernMode variant type for a shared-component member of TwilioWarmConferenceTransferConfigOutputPostDialDigits
class TwilioWarmConferenceTransferConfigOutputPostDialDigits_Dynamic(
    PostDialDigitsDynamicVariable
):
    type: Literal["dynamic"] = Field(default="dynamic")


# Union type for TwilioWarmConferenceTransferConfigOutputPostDialDigits
# Pydantic selects the member by the value of its "type" field
TwilioWarmConferenceTransferConfigOutputPostDialDigits = Annotated[
    Union[
        TwilioWarmConferenceTransferConfigOutputPostDialDigits_Static,
        TwilioWarmConferenceTransferConfigOutputPostDialDigits_Dynamic,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of TwilioWarmConferenceTransferConfigOutputPostDialDigits
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

TwilioWarmConferenceTransferConfigOutputPostDialDigits_adapter: TypeAdapter[Any] = (
    TypeAdapter(TwilioWarmConferenceTransferConfigOutputPostDialDigits)
)


TwilioWarmConferenceTransferConfigOutputType = typing.Union[
    typing.Literal["twilio_warm_conference_transfer"], typing.Any
]


class TwilioWarmConferenceTransferConfigOutput(BaseModel):
    """TwilioWarmConferenceTransferConfigOutput

    :param transfer_destination: transfer_destination
    :type transfer_destination: TwilioWarmConferenceTransferConfigOutputTransferDestination
    :param post_dial_digits: DTMF digits to send after the call connects (e.g. 'ww1234' for an extension). Static or a dynamic variable reference. Use 'w' for a 0.5s pause.
    :type post_dial_digits: TwilioWarmConferenceTransferConfigOutputPostDialDigits
    :param type: type
    :type type: TwilioWarmConferenceTransferConfigOutputType
    """

    transfer_destination: TwilioWarmConferenceTransferConfigOutputTransferDestination
    post_dial_digits: Optional[
        TwilioWarmConferenceTransferConfigOutputPostDialDigits
    ] = Field(
        description="DTMF digits to send after the call connects (e.g. 'ww1234' for an extension). Static or a dynamic variable reference. Use 'w' for a 0.5s pause."
    )
    type: TwilioWarmConferenceTransferConfigOutputType = Field(
        default="twilio_warm_conference_transfer"
    )
