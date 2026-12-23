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
from .transfer_type_enum import TransferTypeEnum
from .uui_transfer_config import UuiTransferConfig
from .custom_sip_header import CustomSipHeader
from .custom_sip_header_with_dynamic_variable import CustomSipHeaderWithDynamicVariable
from .phone_number_transfer_destination import PhoneNumberTransferDestination
from .sip_uri_transfer_destination import SipUriTransferDestination
from .phone_number_dynamic_variable_transfer_destination import (
    PhoneNumberDynamicVariableTransferDestination,
)
from .sip_uri_dynamic_variable_transfer_destination import (
    SipUriDynamicVariableTransferDestination,
)
from .post_dial_digits_static import PostDialDigitsStatic
from .post_dial_digits_dynamic_variable import PostDialDigitsDynamicVariable


class PhoneNumberTransfer(BaseModel):
    """PhoneNumberTransfer

    :param custom_sip_headers: Custom SIP headers to include when transferring the call. Each header can be either a static value or a dynamic variable reference., defaults to None
    :type custom_sip_headers: List[PhoneNumberTransferCustomSipHeadersItem], optional
    :param transfer_destination: transfer_destination
    :type transfer_destination: PhoneNumberTransferTransferDestination
    :param transfer_type: transfer_type, defaults to None
    :type transfer_type: TransferTypeEnum, optional
    :param sip_refer_play_dialtone: When True, a ringing tone is played on the original call leg while a SIP REFER transfer completes. The tone is carried over RTP to the SIP peer executing the REFER, so disable this if the receiving system (e.g. an SBC or contact center) should not hear it. When disabled the caller hears silence until the transfer completes. SIP REFER transfers only., defaults to None
    :type sip_refer_play_dialtone: bool, optional
    :param uui: User-to-User Information (RFC 7433) to attach to SIP REFER transfers. Carries call context such as CRM identifiers or escalation reason across the transfer boundary., defaults to None
    :type uui: UuiTransferConfig, optional
    :param post_dial_digits: DTMF digits to send after call connects (e.g., 'ww1234' for extension). Can be either a static value or a dynamic variable reference. Use 'w' for 0.5s pause. Only supported for Twilio transfers., defaults to None
    :type post_dial_digits: PhoneNumberTransferPostDialDigits, optional
    :param phone_number: phone_number, defaults to None
    :type phone_number: str, optional
    :param condition: condition
    :type condition: str
    """

    custom_sip_headers: Optional[List[PhoneNumberTransferCustomSipHeadersItem]] = Field(
        default=None,
        description="Custom SIP headers to include when transferring the call. Each header can be either a static value or a dynamic variable reference.",
    )
    transfer_destination: PhoneNumberTransferTransferDestination
    transfer_type: Optional[TransferTypeEnum] = Field(default=None)
    sip_refer_play_dialtone: Optional[bool] = Field(
        default=None,
        description="When True, a ringing tone is played on the original call leg while a SIP REFER transfer completes. The tone is carried over RTP to the SIP peer executing the REFER, so disable this if the receiving system (e.g. an SBC or contact center) should not hear it. When disabled the caller hears silence until the transfer completes. SIP REFER transfers only.",
    )
    uui: Optional[UuiTransferConfig] = Field(
        default=None,
        description="User-to-User Information (RFC 7433) to attach to SIP REFER transfers. Carries call context such as CRM identifiers or escalation reason across the transfer boundary.",
    )
    post_dial_digits: Optional[PhoneNumberTransferPostDialDigits] = Field(
        default=None,
        description="DTMF digits to send after call connects (e.g., 'ww1234' for extension). Can be either a static value or a dynamic variable reference. Use 'w' for 0.5s pause. Only supported for Twilio transfers.",
    )
    phone_number: Optional[str] = Field(default=None)
    condition: str


# fernMode variant type for a shared-component member of PhoneNumberTransferCustomSipHeadersItem
class PhoneNumberTransferCustomSipHeadersItem_Static(CustomSipHeader):
    type: Literal["static"] = Field(default="static")


# fernMode variant type for a shared-component member of PhoneNumberTransferCustomSipHeadersItem
class PhoneNumberTransferCustomSipHeadersItem_Dynamic(
    CustomSipHeaderWithDynamicVariable
):
    type: Literal["dynamic"] = Field(default="dynamic")


# Union type for PhoneNumberTransferCustomSipHeadersItem
# Pydantic selects the member by the value of its "type" field
PhoneNumberTransferCustomSipHeadersItem = Annotated[
    Union[
        PhoneNumberTransferCustomSipHeadersItem_Static,
        PhoneNumberTransferCustomSipHeadersItem_Dynamic,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of PhoneNumberTransferCustomSipHeadersItem
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PhoneNumberTransferCustomSipHeadersItem_adapter: TypeAdapter[Any] = TypeAdapter(
    PhoneNumberTransferCustomSipHeadersItem
)


# fernMode variant type for a shared-component member of PhoneNumberTransferTransferDestination
class PhoneNumberTransferTransferDestination_Phone(PhoneNumberTransferDestination):
    type: Literal["phone"] = Field(default="phone")


# fernMode variant type for a shared-component member of PhoneNumberTransferTransferDestination
class PhoneNumberTransferTransferDestination_SipUri(SipUriTransferDestination):
    type: Literal["sip_uri"] = Field(default="sip_uri")


# fernMode variant type for a shared-component member of PhoneNumberTransferTransferDestination
class PhoneNumberTransferTransferDestination_PhoneDynamicVariable(
    PhoneNumberDynamicVariableTransferDestination
):
    type: Literal["phone_dynamic_variable"] = Field(default="phone_dynamic_variable")


# fernMode variant type for a shared-component member of PhoneNumberTransferTransferDestination
class PhoneNumberTransferTransferDestination_SipUriDynamicVariable(
    SipUriDynamicVariableTransferDestination
):
    type: Literal["sip_uri_dynamic_variable"] = Field(
        default="sip_uri_dynamic_variable"
    )


# Union type for PhoneNumberTransferTransferDestination
# Pydantic selects the member by the value of its "type" field
PhoneNumberTransferTransferDestination = Annotated[
    Union[
        PhoneNumberTransferTransferDestination_Phone,
        PhoneNumberTransferTransferDestination_SipUri,
        PhoneNumberTransferTransferDestination_PhoneDynamicVariable,
        PhoneNumberTransferTransferDestination_SipUriDynamicVariable,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of PhoneNumberTransferTransferDestination
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PhoneNumberTransferTransferDestination_adapter: TypeAdapter[Any] = TypeAdapter(
    PhoneNumberTransferTransferDestination
)


# fernMode variant type for a shared-component member of PhoneNumberTransferPostDialDigits
class PhoneNumberTransferPostDialDigits_Static(PostDialDigitsStatic):
    type: Literal["static"] = Field(default="static")


# fernMode variant type for a shared-component member of PhoneNumberTransferPostDialDigits
class PhoneNumberTransferPostDialDigits_Dynamic(PostDialDigitsDynamicVariable):
    type: Literal["dynamic"] = Field(default="dynamic")


# Union type for PhoneNumberTransferPostDialDigits
# Pydantic selects the member by the value of its "type" field
PhoneNumberTransferPostDialDigits = Annotated[
    Union[
        PhoneNumberTransferPostDialDigits_Static,
        PhoneNumberTransferPostDialDigits_Dynamic,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of PhoneNumberTransferPostDialDigits
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PhoneNumberTransferPostDialDigits_adapter: TypeAdapter[Any] = TypeAdapter(
    PhoneNumberTransferPostDialDigits
)


# Rebuild model to resolve forward references from submodels
PhoneNumberTransfer.model_rebuild()
