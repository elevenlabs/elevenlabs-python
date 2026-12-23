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
from .withheld import Withheld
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
from .uui_transfer_config import UuiTransferConfig
from .post_dial_digits_static import PostDialDigitsStatic
from .post_dial_digits_dynamic_variable import PostDialDigitsDynamicVariable


# fernMode variant type for a shared-component member of CustomSipHeaders11
class CustomSipHeaders11_Static(CustomSipHeader):
    type: Literal["static"] = Field(default="static")


# fernMode variant type for a shared-component member of CustomSipHeaders11
class CustomSipHeaders11_Dynamic(CustomSipHeaderWithDynamicVariable):
    type: Literal["dynamic"] = Field(default="dynamic")


# Union type for CustomSipHeaders11
# Pydantic selects the member by the value of its "type" field
CustomSipHeaders11 = Annotated[
    Union[CustomSipHeaders11_Static, CustomSipHeaders11_Dynamic],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of CustomSipHeaders11
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

CustomSipHeaders11_adapter: TypeAdapter[Any] = TypeAdapter(CustomSipHeaders11)


# Union type for PermittedPhoneNumberTransferCustomSipHeaders
# Pydantic will attempt to validate against each type in order
PermittedPhoneNumberTransferCustomSipHeaders = Union[List[CustomSipHeaders11], Withheld]
# TypeAdapter for runtime validation of PermittedPhoneNumberTransferCustomSipHeaders
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedPhoneNumberTransferCustomSipHeaders_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedPhoneNumberTransferCustomSipHeaders
)


# fernMode variant type for a shared-component member of TransferDestination11
class TransferDestination11_Phone(PhoneNumberTransferDestination):
    type: Literal["phone"] = Field(default="phone")


# fernMode variant type for a shared-component member of TransferDestination11
class TransferDestination11_SipUri(SipUriTransferDestination):
    type: Literal["sip_uri"] = Field(default="sip_uri")


# fernMode variant type for a shared-component member of TransferDestination11
class TransferDestination11_PhoneDynamicVariable(
    PhoneNumberDynamicVariableTransferDestination
):
    type: Literal["phone_dynamic_variable"] = Field(default="phone_dynamic_variable")


# fernMode variant type for a shared-component member of TransferDestination11
class TransferDestination11_SipUriDynamicVariable(
    SipUriDynamicVariableTransferDestination
):
    type: Literal["sip_uri_dynamic_variable"] = Field(
        default="sip_uri_dynamic_variable"
    )


# Union type for TransferDestination11
# Pydantic selects the member by the value of its "type" field
TransferDestination11 = Annotated[
    Union[
        TransferDestination11_Phone,
        TransferDestination11_SipUri,
        TransferDestination11_PhoneDynamicVariable,
        TransferDestination11_SipUriDynamicVariable,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of TransferDestination11
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

TransferDestination11_adapter: TypeAdapter[Any] = TypeAdapter(TransferDestination11)


# Union type for PermittedPhoneNumberTransferTransferDestination
# Pydantic will attempt to validate against each type in order
PermittedPhoneNumberTransferTransferDestination = Union[
    PhoneNumberTransferDestination,
    SipUriTransferDestination,
    PhoneNumberDynamicVariableTransferDestination,
    SipUriDynamicVariableTransferDestination,
    Withheld,
]
# TypeAdapter for runtime validation of PermittedPhoneNumberTransferTransferDestination
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedPhoneNumberTransferTransferDestination_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedPhoneNumberTransferTransferDestination
)


# Union type for PermittedPhoneNumberTransferUui
# Pydantic will attempt to validate against each type in order
PermittedPhoneNumberTransferUui = Union[UuiTransferConfig, Withheld]
# TypeAdapter for runtime validation of PermittedPhoneNumberTransferUui
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedPhoneNumberTransferUui_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedPhoneNumberTransferUui
)


# fernMode variant type for a shared-component member of PostDialDigits11
class PostDialDigits11_Static(PostDialDigitsStatic):
    type: Literal["static"] = Field(default="static")


# fernMode variant type for a shared-component member of PostDialDigits11
class PostDialDigits11_Dynamic(PostDialDigitsDynamicVariable):
    type: Literal["dynamic"] = Field(default="dynamic")


# Union type for PostDialDigits11
# Pydantic selects the member by the value of its "type" field
PostDialDigits11 = Annotated[
    Union[PostDialDigits11_Static, PostDialDigits11_Dynamic],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of PostDialDigits11
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PostDialDigits11_adapter: TypeAdapter[Any] = TypeAdapter(PostDialDigits11)


# Union type for PermittedPhoneNumberTransferPostDialDigits
# Pydantic will attempt to validate against each type in order
PermittedPhoneNumberTransferPostDialDigits = Union[
    PostDialDigitsStatic, PostDialDigitsDynamicVariable, Withheld
]
# TypeAdapter for runtime validation of PermittedPhoneNumberTransferPostDialDigits
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedPhoneNumberTransferPostDialDigits_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedPhoneNumberTransferPostDialDigits
)


# Union type for PermittedPhoneNumberTransferPhoneNumber
# Pydantic will attempt to validate against each type in order
PermittedPhoneNumberTransferPhoneNumber = Union[str, Withheld]
# TypeAdapter for runtime validation of PermittedPhoneNumberTransferPhoneNumber
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedPhoneNumberTransferPhoneNumber_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedPhoneNumberTransferPhoneNumber
)


class PermittedPhoneNumberTransfer(BaseModel):
    """PermittedPhoneNumberTransfer

    :param custom_sip_headers: Custom SIP headers to include when transferring the call. Each header can be either a static value or a dynamic variable reference., defaults to None
    :type custom_sip_headers: PermittedPhoneNumberTransferCustomSipHeaders, optional
    :param transfer_destination: transfer_destination
    :type transfer_destination: PermittedPhoneNumberTransferTransferDestination
    :param transfer_type: transfer_type, defaults to None
    :type transfer_type: TransferTypeEnum, optional
    :param sip_refer_play_dialtone: When True, a ringing tone is played on the original call leg while a SIP REFER transfer completes. The tone is carried over RTP to the SIP peer executing the REFER, so disable this if the receiving system (e.g. an SBC or contact center) should not hear it. When disabled the caller hears silence until the transfer completes. SIP REFER transfers only., defaults to None
    :type sip_refer_play_dialtone: bool, optional
    :param uui: User-to-User Information (RFC 7433) to attach to SIP REFER transfers. Carries call context such as CRM identifiers or escalation reason across the transfer boundary., defaults to None
    :type uui: PermittedPhoneNumberTransferUui, optional
    :param post_dial_digits: DTMF digits to send after call connects (e.g., 'ww1234' for extension). Can be either a static value or a dynamic variable reference. Use 'w' for 0.5s pause. Only supported for Twilio transfers., defaults to None
    :type post_dial_digits: PermittedPhoneNumberTransferPostDialDigits, optional
    :param phone_number: phone_number, defaults to None
    :type phone_number: PermittedPhoneNumberTransferPhoneNumber, optional
    :param condition: condition
    :type condition: str
    """

    custom_sip_headers: Optional[PermittedPhoneNumberTransferCustomSipHeaders] = Field(
        default=None,
        description="Custom SIP headers to include when transferring the call. Each header can be either a static value or a dynamic variable reference.",
    )
    transfer_destination: PermittedPhoneNumberTransferTransferDestination
    transfer_type: Optional[TransferTypeEnum] = Field(default=None)
    sip_refer_play_dialtone: Optional[bool] = Field(
        default=None,
        description="When True, a ringing tone is played on the original call leg while a SIP REFER transfer completes. The tone is carried over RTP to the SIP peer executing the REFER, so disable this if the receiving system (e.g. an SBC or contact center) should not hear it. When disabled the caller hears silence until the transfer completes. SIP REFER transfers only.",
    )
    uui: Optional[PermittedPhoneNumberTransferUui] = Field(
        default=None,
        description="User-to-User Information (RFC 7433) to attach to SIP REFER transfers. Carries call context such as CRM identifiers or escalation reason across the transfer boundary.",
    )
    post_dial_digits: Optional[PermittedPhoneNumberTransferPostDialDigits] = Field(
        default=None,
        description="DTMF digits to send after call connects (e.g., 'ww1234' for extension). Can be either a static value or a dynamic variable reference. Use 'w' for 0.5s pause. Only supported for Twilio transfers.",
    )
    phone_number: Optional[PermittedPhoneNumberTransferPhoneNumber] = Field(
        default=None
    )
    condition: str
