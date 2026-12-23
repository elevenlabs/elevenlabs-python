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


# fernMode variant type for a shared-component member of TwilioWarmConferenceTransferConfigInputTransferDestination
class TwilioWarmConferenceTransferConfigInputTransferDestination_Phone(
    PhoneDestinationInput
):
    type: Literal["phone"] = Field(default="phone")


# fernMode variant type for a shared-component member of TwilioWarmConferenceTransferConfigInputTransferDestination
class TwilioWarmConferenceTransferConfigInputTransferDestination_PhoneDynamicVariable(
    PhoneDynamicVariableDestinationInput
):
    type: Literal["phone_dynamic_variable"] = Field(default="phone_dynamic_variable")


# Union type for TwilioWarmConferenceTransferConfigInputTransferDestination
# Pydantic selects the member by the value of its "type" field
TwilioWarmConferenceTransferConfigInputTransferDestination = Annotated[
    Union[
        TwilioWarmConferenceTransferConfigInputTransferDestination_Phone,
        TwilioWarmConferenceTransferConfigInputTransferDestination_PhoneDynamicVariable,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of TwilioWarmConferenceTransferConfigInputTransferDestination
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

TwilioWarmConferenceTransferConfigInputTransferDestination_adapter: TypeAdapter[Any] = (
    TypeAdapter(TwilioWarmConferenceTransferConfigInputTransferDestination)
)


# fernMode variant type for a shared-component member of TwilioWarmConferenceTransferConfigInputPostDialDigits
class TwilioWarmConferenceTransferConfigInputPostDialDigits_Static(
    PostDialDigitsStatic
):
    type: Literal["static"] = Field(default="static")


# fernMode variant type for a shared-component member of TwilioWarmConferenceTransferConfigInputPostDialDigits
class TwilioWarmConferenceTransferConfigInputPostDialDigits_Dynamic(
    PostDialDigitsDynamicVariable
):
    type: Literal["dynamic"] = Field(default="dynamic")


# Union type for TwilioWarmConferenceTransferConfigInputPostDialDigits
# Pydantic selects the member by the value of its "type" field
TwilioWarmConferenceTransferConfigInputPostDialDigits = Annotated[
    Union[
        TwilioWarmConferenceTransferConfigInputPostDialDigits_Static,
        TwilioWarmConferenceTransferConfigInputPostDialDigits_Dynamic,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of TwilioWarmConferenceTransferConfigInputPostDialDigits
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

TwilioWarmConferenceTransferConfigInputPostDialDigits_adapter: TypeAdapter[Any] = (
    TypeAdapter(TwilioWarmConferenceTransferConfigInputPostDialDigits)
)


TwilioWarmConferenceTransferConfigInputType = typing.Union[
    typing.Literal["twilio_warm_conference_transfer"], typing.Any
]


class TwilioWarmConferenceTransferConfigInput(BaseModel):
    """TwilioWarmConferenceTransferConfigInput

    :param transfer_destination: transfer_destination
    :type transfer_destination: TwilioWarmConferenceTransferConfigInputTransferDestination
    :param post_dial_digits: DTMF digits to send after the call connects (e.g. 'ww1234' for an extension). Static or a dynamic variable reference. Use 'w' for a 0.5s pause., defaults to None
    :type post_dial_digits: TwilioWarmConferenceTransferConfigInputPostDialDigits, optional
    :param type: type, defaults to None
    :type type: TwilioWarmConferenceTransferConfigInputType, optional
    """

    transfer_destination: TwilioWarmConferenceTransferConfigInputTransferDestination
    post_dial_digits: Optional[
        TwilioWarmConferenceTransferConfigInputPostDialDigits
    ] = Field(
        default=None,
        description="DTMF digits to send after the call connects (e.g. 'ww1234' for an extension). Static or a dynamic variable reference. Use 'w' for a 0.5s pause.",
    )
    type: Optional[TwilioWarmConferenceTransferConfigInputType] = Field(default=None)
