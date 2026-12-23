from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Literal
from pydantic import Field
from .get_phone_number_twilio_response_model import GetPhoneNumberTwilioResponseModel
from .get_phone_number_exotel_response_model import GetPhoneNumberExotelResponseModel
from .get_phone_number_sip_trunk_response_model import (
    GetPhoneNumberSipTrunkResponseModel,
)


# fernMode variant type for a shared-component member of UpdatePhoneNumbersResponse
class UpdatePhoneNumbersResponse_Twilio(GetPhoneNumberTwilioResponseModel):
    provider: Literal["twilio"] = Field(default="twilio", description="Phone provider")


# fernMode variant type for a shared-component member of UpdatePhoneNumbersResponse
class UpdatePhoneNumbersResponse_Exotel(GetPhoneNumberExotelResponseModel):
    provider: Literal["exotel"] = Field(default="exotel", description="Phone provider")


# fernMode variant type for a shared-component member of UpdatePhoneNumbersResponse
class UpdatePhoneNumbersResponse_SipTrunk(GetPhoneNumberSipTrunkResponseModel):
    provider: Literal["sip_trunk"] = Field(
        default="sip_trunk", description="Phone provider"
    )


# Union type for UpdatePhoneNumbersResponse
# Pydantic selects the member by the value of its "provider" field
UpdatePhoneNumbersResponse = Annotated[
    Union[
        UpdatePhoneNumbersResponse_Twilio,
        UpdatePhoneNumbersResponse_Exotel,
        UpdatePhoneNumbersResponse_SipTrunk,
    ],
    Field(discriminator="provider"),
]
# TypeAdapter for runtime validation of UpdatePhoneNumbersResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

UpdatePhoneNumbersResponse_adapter: TypeAdapter[Any] = TypeAdapter(
    UpdatePhoneNumbersResponse
)
