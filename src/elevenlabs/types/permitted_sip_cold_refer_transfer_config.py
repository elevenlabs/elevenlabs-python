from __future__ import annotations
import typing
from typing import Union
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Literal
from .utils.base_model import BaseModel
from .withheld import Withheld
from .custom_sip_header import CustomSipHeader
from .custom_sip_header_with_dynamic_variable import CustomSipHeaderWithDynamicVariable
from .phone_destination_output import PhoneDestinationOutput
from .sip_uri_destination_output import SipUriDestinationOutput
from .phone_dynamic_variable_destination_output import (
    PhoneDynamicVariableDestinationOutput,
)
from .sip_uri_dynamic_variable_destination_output import (
    SipUriDynamicVariableDestinationOutput,
)
from .uui_transfer_config import UuiTransferConfig


# fernMode variant type for a shared-component member of CustomSipHeaders13
class CustomSipHeaders13_Static(CustomSipHeader):
    type: Literal["static"] = Field(default="static")


# fernMode variant type for a shared-component member of CustomSipHeaders13
class CustomSipHeaders13_Dynamic(CustomSipHeaderWithDynamicVariable):
    type: Literal["dynamic"] = Field(default="dynamic")


# Union type for CustomSipHeaders13
# Pydantic selects the member by the value of its "type" field
CustomSipHeaders13 = Annotated[
    Union[CustomSipHeaders13_Static, CustomSipHeaders13_Dynamic],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of CustomSipHeaders13
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

CustomSipHeaders13_adapter: TypeAdapter[Any] = TypeAdapter(CustomSipHeaders13)


# Union type for PermittedSipColdReferTransferConfigCustomSipHeaders
# Pydantic will attempt to validate against each type in order
PermittedSipColdReferTransferConfigCustomSipHeaders = Union[
    List[CustomSipHeaders13], Withheld
]
# TypeAdapter for runtime validation of PermittedSipColdReferTransferConfigCustomSipHeaders
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedSipColdReferTransferConfigCustomSipHeaders_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedSipColdReferTransferConfigCustomSipHeaders)
)


# fernMode variant type for a shared-component member of TransferDestination15
class TransferDestination15_Phone(PhoneDestinationOutput):
    type: Literal["phone"] = Field(default="phone")


# fernMode variant type for a shared-component member of TransferDestination15
class TransferDestination15_SipUri(SipUriDestinationOutput):
    type: Literal["sip_uri"] = Field(default="sip_uri")


# fernMode variant type for a shared-component member of TransferDestination15
class TransferDestination15_PhoneDynamicVariable(PhoneDynamicVariableDestinationOutput):
    type: Literal["phone_dynamic_variable"] = Field(default="phone_dynamic_variable")


# fernMode variant type for a shared-component member of TransferDestination15
class TransferDestination15_SipUriDynamicVariable(
    SipUriDynamicVariableDestinationOutput
):
    type: Literal["sip_uri_dynamic_variable"] = Field(
        default="sip_uri_dynamic_variable"
    )


# Union type for TransferDestination15
# Pydantic selects the member by the value of its "type" field
TransferDestination15 = Annotated[
    Union[
        TransferDestination15_Phone,
        TransferDestination15_SipUri,
        TransferDestination15_PhoneDynamicVariable,
        TransferDestination15_SipUriDynamicVariable,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of TransferDestination15
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

TransferDestination15_adapter: TypeAdapter[Any] = TypeAdapter(TransferDestination15)


# Union type for PermittedSipColdReferTransferConfigTransferDestination
# Pydantic will attempt to validate against each type in order
PermittedSipColdReferTransferConfigTransferDestination = Union[
    PhoneDestinationOutput,
    SipUriDestinationOutput,
    PhoneDynamicVariableDestinationOutput,
    SipUriDynamicVariableDestinationOutput,
    Withheld,
]
# TypeAdapter for runtime validation of PermittedSipColdReferTransferConfigTransferDestination
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedSipColdReferTransferConfigTransferDestination_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedSipColdReferTransferConfigTransferDestination)
)


PermittedSipColdReferTransferConfigType = typing.Union[
    typing.Literal["sip_cold_refer_transfer"], typing.Any
]

# Union type for PermittedSipColdReferTransferConfigUui
# Pydantic will attempt to validate against each type in order
PermittedSipColdReferTransferConfigUui = Union[UuiTransferConfig, Withheld]
# TypeAdapter for runtime validation of PermittedSipColdReferTransferConfigUui
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedSipColdReferTransferConfigUui_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedSipColdReferTransferConfigUui
)


class PermittedSipColdReferTransferConfig(BaseModel):
    """PermittedSipColdReferTransferConfig

    :param custom_sip_headers: Custom SIP headers to include when transferring the call. Each header can be either a static value or a dynamic variable reference.
    :type custom_sip_headers: PermittedSipColdReferTransferConfigCustomSipHeaders
    :param transfer_destination: transfer_destination
    :type transfer_destination: PermittedSipColdReferTransferConfigTransferDestination
    :param type: type
    :type type: PermittedSipColdReferTransferConfigType
    :param uui: User-to-User Information (RFC 7433) attached to the REFER. Carries call context such as CRM identifiers or escalation reason across the transfer boundary.
    :type uui: PermittedSipColdReferTransferConfigUui
    :param play_dialtone: Play a ringing tone on the original call leg while the REFER completes. Disable if the receiving SBC/contact center should not hear it; the caller then hears silence until the transfer completes.
    :type play_dialtone: bool
    """

    custom_sip_headers: PermittedSipColdReferTransferConfigCustomSipHeaders = Field(
        description="Custom SIP headers to include when transferring the call. Each header can be either a static value or a dynamic variable reference."
    )
    transfer_destination: PermittedSipColdReferTransferConfigTransferDestination
    type: PermittedSipColdReferTransferConfigType = Field(
        default="sip_cold_refer_transfer"
    )
    uui: Optional[PermittedSipColdReferTransferConfigUui] = Field(
        description="User-to-User Information (RFC 7433) attached to the REFER. Carries call context such as CRM identifiers or escalation reason across the transfer boundary."
    )
    play_dialtone: bool = Field(
        description="Play a ringing tone on the original call leg while the REFER completes. Disable if the receiving SBC/contact center should not hear it; the caller then hears silence until the transfer completes."
    )
