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
from .get_phone_number_twilio_response_model import GetPhoneNumberTwilioResponseModel
from .get_phone_number_exotel_response_model import GetPhoneNumberExotelResponseModel
from .get_phone_number_sip_trunk_response_model import (
    GetPhoneNumberSipTrunkResponseModel,
)


# fernMode variant type for a shared-component member of GetPhoneNumbersPageResponseModelPhoneNumbersItem
class GetPhoneNumbersPageResponseModelPhoneNumbersItem_Twilio(
    GetPhoneNumberTwilioResponseModel
):
    provider: Literal["twilio"] = Field(default="twilio", description="Phone provider")


# fernMode variant type for a shared-component member of GetPhoneNumbersPageResponseModelPhoneNumbersItem
class GetPhoneNumbersPageResponseModelPhoneNumbersItem_Exotel(
    GetPhoneNumberExotelResponseModel
):
    provider: Literal["exotel"] = Field(default="exotel", description="Phone provider")


# fernMode variant type for a shared-component member of GetPhoneNumbersPageResponseModelPhoneNumbersItem
class GetPhoneNumbersPageResponseModelPhoneNumbersItem_SipTrunk(
    GetPhoneNumberSipTrunkResponseModel
):
    provider: Literal["sip_trunk"] = Field(
        default="sip_trunk", description="Phone provider"
    )


# Union type for GetPhoneNumbersPageResponseModelPhoneNumbersItem
# Pydantic selects the member by the value of its "provider" field
GetPhoneNumbersPageResponseModelPhoneNumbersItem = Annotated[
    Union[
        GetPhoneNumbersPageResponseModelPhoneNumbersItem_Twilio,
        GetPhoneNumbersPageResponseModelPhoneNumbersItem_Exotel,
        GetPhoneNumbersPageResponseModelPhoneNumbersItem_SipTrunk,
    ],
    Field(discriminator="provider"),
]
# TypeAdapter for runtime validation of GetPhoneNumbersPageResponseModelPhoneNumbersItem
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

GetPhoneNumbersPageResponseModelPhoneNumbersItem_adapter: TypeAdapter[Any] = (
    TypeAdapter(GetPhoneNumbersPageResponseModelPhoneNumbersItem)
)


class GetPhoneNumbersPageResponseModel(BaseModel):
    """GetPhoneNumbersPageResponseModel

    :param phone_numbers: The phone numbers on this page
    :type phone_numbers: List[GetPhoneNumbersPageResponseModelPhoneNumbersItem]
    :param next_cursor: Pass this value as `cursor` to fetch the next page. Null when there are no more results., defaults to None
    :type next_cursor: str, optional
    :param has_more: Whether there are more results available, defaults to None
    :type has_more: bool, optional
    """

    phone_numbers: List[GetPhoneNumbersPageResponseModelPhoneNumbersItem] = Field(
        description="The phone numbers on this page"
    )
    next_cursor: Optional[str] = Field(
        default=None,
        description="Pass this value as `cursor` to fetch the next page. Null when there are no more results.",
    )
    has_more: Optional[bool] = Field(
        default=None, description="Whether there are more results available"
    )
