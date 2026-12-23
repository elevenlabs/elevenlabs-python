from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Literal
from pydantic import Field
from .create_twilio_phone_number_request import CreateTwilioPhoneNumberRequest
from .create_exotel_phone_number_request import CreateExotelPhoneNumberRequest
from .create_sip_trunk_phone_number_request import CreateSipTrunkPhoneNumberRequest


# fernMode variant type for a shared-component member of CreatePhoneNumbersRequestBody
class CreatePhoneNumbersRequestBody_Twilio(CreateTwilioPhoneNumberRequest):
    provider: Literal["twilio"] = Field(default="twilio")


# fernMode variant type for a shared-component member of CreatePhoneNumbersRequestBody
class CreatePhoneNumbersRequestBody_Exotel(CreateExotelPhoneNumberRequest):
    provider: Literal["exotel"] = Field(default="exotel")


# fernMode variant type for a shared-component member of CreatePhoneNumbersRequestBody
class CreatePhoneNumbersRequestBody_SipTrunk(CreateSipTrunkPhoneNumberRequest):
    provider: Literal["sip_trunk"] = Field(default="sip_trunk")


# Union type for CreatePhoneNumbersRequestBody
# Pydantic selects the member by the value of its "provider" field
CreatePhoneNumbersRequestBody = Annotated[
    Union[
        CreatePhoneNumbersRequestBody_Twilio,
        CreatePhoneNumbersRequestBody_Exotel,
        CreatePhoneNumbersRequestBody_SipTrunk,
    ],
    Field(discriminator="provider"),
]
# TypeAdapter for runtime validation of CreatePhoneNumbersRequestBody
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

CreatePhoneNumbersRequestBody_adapter: TypeAdapter[Any] = TypeAdapter(
    CreatePhoneNumbersRequestBody
)
