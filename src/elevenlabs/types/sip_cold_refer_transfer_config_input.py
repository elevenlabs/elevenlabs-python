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
from .uui_transfer_config import UuiTransferConfig
from .custom_sip_header import CustomSipHeader
from .custom_sip_header_with_dynamic_variable import CustomSipHeaderWithDynamicVariable
from .phone_destination_input import PhoneDestinationInput
from .sip_uri_destination_input import SipUriDestinationInput
from .phone_dynamic_variable_destination_input import (
    PhoneDynamicVariableDestinationInput,
)
from .sip_uri_dynamic_variable_destination_input import (
    SipUriDynamicVariableDestinationInput,
)


# fernMode variant type for a shared-component member of SipColdReferTransferConfigInputCustomSipHeadersItem
class SipColdReferTransferConfigInputCustomSipHeadersItem_Static(CustomSipHeader):
    type: Literal["static"] = Field(default="static")


# fernMode variant type for a shared-component member of SipColdReferTransferConfigInputCustomSipHeadersItem
class SipColdReferTransferConfigInputCustomSipHeadersItem_Dynamic(
    CustomSipHeaderWithDynamicVariable
):
    type: Literal["dynamic"] = Field(default="dynamic")


# Union type for SipColdReferTransferConfigInputCustomSipHeadersItem
# Pydantic selects the member by the value of its "type" field
SipColdReferTransferConfigInputCustomSipHeadersItem = Annotated[
    Union[
        SipColdReferTransferConfigInputCustomSipHeadersItem_Static,
        SipColdReferTransferConfigInputCustomSipHeadersItem_Dynamic,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of SipColdReferTransferConfigInputCustomSipHeadersItem
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

SipColdReferTransferConfigInputCustomSipHeadersItem_adapter: TypeAdapter[Any] = (
    TypeAdapter(SipColdReferTransferConfigInputCustomSipHeadersItem)
)


# fernMode variant type for a shared-component member of SipColdReferTransferConfigInputTransferDestination
class SipColdReferTransferConfigInputTransferDestination_Phone(PhoneDestinationInput):
    type: Literal["phone"] = Field(default="phone")


# fernMode variant type for a shared-component member of SipColdReferTransferConfigInputTransferDestination
class SipColdReferTransferConfigInputTransferDestination_SipUri(SipUriDestinationInput):
    type: Literal["sip_uri"] = Field(default="sip_uri")


# fernMode variant type for a shared-component member of SipColdReferTransferConfigInputTransferDestination
class SipColdReferTransferConfigInputTransferDestination_PhoneDynamicVariable(
    PhoneDynamicVariableDestinationInput
):
    type: Literal["phone_dynamic_variable"] = Field(default="phone_dynamic_variable")


# fernMode variant type for a shared-component member of SipColdReferTransferConfigInputTransferDestination
class SipColdReferTransferConfigInputTransferDestination_SipUriDynamicVariable(
    SipUriDynamicVariableDestinationInput
):
    type: Literal["sip_uri_dynamic_variable"] = Field(
        default="sip_uri_dynamic_variable"
    )


# Union type for SipColdReferTransferConfigInputTransferDestination
# Pydantic selects the member by the value of its "type" field
SipColdReferTransferConfigInputTransferDestination = Annotated[
    Union[
        SipColdReferTransferConfigInputTransferDestination_Phone,
        SipColdReferTransferConfigInputTransferDestination_SipUri,
        SipColdReferTransferConfigInputTransferDestination_PhoneDynamicVariable,
        SipColdReferTransferConfigInputTransferDestination_SipUriDynamicVariable,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of SipColdReferTransferConfigInputTransferDestination
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

SipColdReferTransferConfigInputTransferDestination_adapter: TypeAdapter[Any] = (
    TypeAdapter(SipColdReferTransferConfigInputTransferDestination)
)


SipColdReferTransferConfigInputType = typing.Union[
    typing.Literal["sip_cold_refer_transfer"], typing.Any
]


class SipColdReferTransferConfigInput(BaseModel):
    """SipColdReferTransferConfigInput

    :param custom_sip_headers: Custom SIP headers to include when transferring the call. Each header can be either a static value or a dynamic variable reference., defaults to None
    :type custom_sip_headers: List[SipColdReferTransferConfigInputCustomSipHeadersItem], optional
    :param transfer_destination: transfer_destination
    :type transfer_destination: SipColdReferTransferConfigInputTransferDestination
    :param type: type, defaults to None
    :type type: SipColdReferTransferConfigInputType, optional
    :param uui: User-to-User Information (RFC 7433) attached to the REFER. Carries call context such as CRM identifiers or escalation reason across the transfer boundary., defaults to None
    :type uui: UuiTransferConfig, optional
    :param play_dialtone: Play a ringing tone on the original call leg while the REFER completes. Disable if the receiving SBC/contact center should not hear it; the caller then hears silence until the transfer completes., defaults to None
    :type play_dialtone: bool, optional
    """

    custom_sip_headers: Optional[
        List[SipColdReferTransferConfigInputCustomSipHeadersItem]
    ] = Field(
        default=None,
        description="Custom SIP headers to include when transferring the call. Each header can be either a static value or a dynamic variable reference.",
    )
    transfer_destination: SipColdReferTransferConfigInputTransferDestination
    type: Optional[SipColdReferTransferConfigInputType] = Field(default=None)
    uui: Optional[UuiTransferConfig] = Field(
        default=None,
        description="User-to-User Information (RFC 7433) attached to the REFER. Carries call context such as CRM identifiers or escalation reason across the transfer boundary.",
    )
    play_dialtone: Optional[bool] = Field(
        default=None,
        description="Play a ringing tone on the original call leg while the REFER completes. Disable if the receiving SBC/contact center should not hear it; the caller then hears silence until the transfer completes.",
    )
