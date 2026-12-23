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
from .transfer_type_enum import TransferTypeEnum
from .uui_transfer_config import UuiTransferConfig
from .position_input import PositionInput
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
from .twilio_transfer_input import TwilioTransferInput
from .sip_transfer_input import SipTransferInput
from .exotel_transfer_input import ExotelTransferInput


# fernMode variant type for a shared-component member of WorkflowPhoneNumberNodeModelInputCustomSipHeadersItem
class WorkflowPhoneNumberNodeModelInputCustomSipHeadersItem_Static(CustomSipHeader):
    type: Literal["static"] = Field(default="static")


# fernMode variant type for a shared-component member of WorkflowPhoneNumberNodeModelInputCustomSipHeadersItem
class WorkflowPhoneNumberNodeModelInputCustomSipHeadersItem_Dynamic(
    CustomSipHeaderWithDynamicVariable
):
    type: Literal["dynamic"] = Field(default="dynamic")


# Union type for WorkflowPhoneNumberNodeModelInputCustomSipHeadersItem
# Pydantic selects the member by the value of its "type" field
WorkflowPhoneNumberNodeModelInputCustomSipHeadersItem = Annotated[
    Union[
        WorkflowPhoneNumberNodeModelInputCustomSipHeadersItem_Static,
        WorkflowPhoneNumberNodeModelInputCustomSipHeadersItem_Dynamic,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of WorkflowPhoneNumberNodeModelInputCustomSipHeadersItem
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

WorkflowPhoneNumberNodeModelInputCustomSipHeadersItem_adapter: TypeAdapter[Any] = (
    TypeAdapter(WorkflowPhoneNumberNodeModelInputCustomSipHeadersItem)
)


# fernMode variant type for a shared-component member of WorkflowPhoneNumberNodeModelInputTransferDestination
class WorkflowPhoneNumberNodeModelInputTransferDestination_Phone(
    PhoneNumberTransferDestination
):
    type: Literal["phone"] = Field(default="phone")


# fernMode variant type for a shared-component member of WorkflowPhoneNumberNodeModelInputTransferDestination
class WorkflowPhoneNumberNodeModelInputTransferDestination_SipUri(
    SipUriTransferDestination
):
    type: Literal["sip_uri"] = Field(default="sip_uri")


# fernMode variant type for a shared-component member of WorkflowPhoneNumberNodeModelInputTransferDestination
class WorkflowPhoneNumberNodeModelInputTransferDestination_PhoneDynamicVariable(
    PhoneNumberDynamicVariableTransferDestination
):
    type: Literal["phone_dynamic_variable"] = Field(default="phone_dynamic_variable")


# fernMode variant type for a shared-component member of WorkflowPhoneNumberNodeModelInputTransferDestination
class WorkflowPhoneNumberNodeModelInputTransferDestination_SipUriDynamicVariable(
    SipUriDynamicVariableTransferDestination
):
    type: Literal["sip_uri_dynamic_variable"] = Field(
        default="sip_uri_dynamic_variable"
    )


# Union type for WorkflowPhoneNumberNodeModelInputTransferDestination
# Pydantic selects the member by the value of its "type" field
WorkflowPhoneNumberNodeModelInputTransferDestination = Annotated[
    Union[
        WorkflowPhoneNumberNodeModelInputTransferDestination_Phone,
        WorkflowPhoneNumberNodeModelInputTransferDestination_SipUri,
        WorkflowPhoneNumberNodeModelInputTransferDestination_PhoneDynamicVariable,
        WorkflowPhoneNumberNodeModelInputTransferDestination_SipUriDynamicVariable,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of WorkflowPhoneNumberNodeModelInputTransferDestination
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

WorkflowPhoneNumberNodeModelInputTransferDestination_adapter: TypeAdapter[Any] = (
    TypeAdapter(WorkflowPhoneNumberNodeModelInputTransferDestination)
)


# fernMode variant type for a shared-component member of WorkflowPhoneNumberNodeModelInputPostDialDigits
class WorkflowPhoneNumberNodeModelInputPostDialDigits_Static(PostDialDigitsStatic):
    type: Literal["static"] = Field(default="static")


# fernMode variant type for a shared-component member of WorkflowPhoneNumberNodeModelInputPostDialDigits
class WorkflowPhoneNumberNodeModelInputPostDialDigits_Dynamic(
    PostDialDigitsDynamicVariable
):
    type: Literal["dynamic"] = Field(default="dynamic")


# Union type for WorkflowPhoneNumberNodeModelInputPostDialDigits
# Pydantic selects the member by the value of its "type" field
WorkflowPhoneNumberNodeModelInputPostDialDigits = Annotated[
    Union[
        WorkflowPhoneNumberNodeModelInputPostDialDigits_Static,
        WorkflowPhoneNumberNodeModelInputPostDialDigits_Dynamic,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of WorkflowPhoneNumberNodeModelInputPostDialDigits
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

WorkflowPhoneNumberNodeModelInputPostDialDigits_adapter: TypeAdapter[Any] = TypeAdapter(
    WorkflowPhoneNumberNodeModelInputPostDialDigits
)


WorkflowPhoneNumberNodeModelInputType = typing.Union[
    typing.Literal["phone_number"], typing.Any
]


# fernMode variant type for a shared-component member of WorkflowPhoneNumberNodeModelInputProviderConfigsItem
class WorkflowPhoneNumberNodeModelInputProviderConfigsItem_Twilio(TwilioTransferInput):
    type: Literal["twilio"] = Field(default="twilio")


# fernMode variant type for a shared-component member of WorkflowPhoneNumberNodeModelInputProviderConfigsItem
class WorkflowPhoneNumberNodeModelInputProviderConfigsItem_SipTrunk(SipTransferInput):
    type: Literal["sip_trunk"] = Field(default="sip_trunk")


# fernMode variant type for a shared-component member of WorkflowPhoneNumberNodeModelInputProviderConfigsItem
class WorkflowPhoneNumberNodeModelInputProviderConfigsItem_Exotel(ExotelTransferInput):
    type: Literal["exotel"] = Field(default="exotel")


# Union type for WorkflowPhoneNumberNodeModelInputProviderConfigsItem
# Pydantic selects the member by the value of its "type" field
WorkflowPhoneNumberNodeModelInputProviderConfigsItem = Annotated[
    Union[
        WorkflowPhoneNumberNodeModelInputProviderConfigsItem_Twilio,
        WorkflowPhoneNumberNodeModelInputProviderConfigsItem_SipTrunk,
        WorkflowPhoneNumberNodeModelInputProviderConfigsItem_Exotel,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of WorkflowPhoneNumberNodeModelInputProviderConfigsItem
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

WorkflowPhoneNumberNodeModelInputProviderConfigsItem_adapter: TypeAdapter[Any] = (
    TypeAdapter(WorkflowPhoneNumberNodeModelInputProviderConfigsItem)
)


class WorkflowPhoneNumberNodeModelInput(BaseModel):
    """WorkflowPhoneNumberNodeModelInput

    :param custom_sip_headers: Custom SIP headers to include when transferring the call. Each header can be either a static value or a dynamic variable reference., defaults to None
    :type custom_sip_headers: List[WorkflowPhoneNumberNodeModelInputCustomSipHeadersItem], optional
    :param transfer_destination: transfer_destination
    :type transfer_destination: WorkflowPhoneNumberNodeModelInputTransferDestination
    :param transfer_type: transfer_type, defaults to None
    :type transfer_type: TransferTypeEnum, optional
    :param sip_refer_play_dialtone: When True, a ringing tone is played on the original call leg while a SIP REFER transfer completes. The tone is carried over RTP to the SIP peer executing the REFER, so disable this if the receiving system (e.g. an SBC or contact center) should not hear it. When disabled the caller hears silence until the transfer completes. SIP REFER transfers only., defaults to None
    :type sip_refer_play_dialtone: bool, optional
    :param uui: User-to-User Information (RFC 7433) to attach to SIP REFER transfers. Carries call context such as CRM identifiers or escalation reason across the transfer boundary., defaults to None
    :type uui: UuiTransferConfig, optional
    :param post_dial_digits: DTMF digits to send after call connects (e.g., 'ww1234' for extension). Can be either a static value or a dynamic variable reference. Use 'w' for 0.5s pause. Only supported for Twilio transfers., defaults to None
    :type post_dial_digits: WorkflowPhoneNumberNodeModelInputPostDialDigits, optional
    :param type: type, defaults to None
    :type type: WorkflowPhoneNumberNodeModelInputType, optional
    :param label: Human-readable label for the node used throughout the UI., defaults to None
    :type label: str, optional
    :param position: position, defaults to None
    :type position: PositionInput, optional
    :param edge_order: The ids of outgoing edges in the order they should be evaluated., defaults to None
    :type edge_order: List[str], optional
    :param provider_configs: Per-provider transfer configuration. Mutually exclusive with a non-empty `transfer_destination`: when present, the configuration matching the call's telephony provider is executed and the legacy transfer fields are ignored., defaults to None
    :type provider_configs: List[WorkflowPhoneNumberNodeModelInputProviderConfigsItem], optional
    """

    custom_sip_headers: Optional[
        List[WorkflowPhoneNumberNodeModelInputCustomSipHeadersItem]
    ] = Field(
        default=None,
        description="Custom SIP headers to include when transferring the call. Each header can be either a static value or a dynamic variable reference.",
    )
    transfer_destination: WorkflowPhoneNumberNodeModelInputTransferDestination
    transfer_type: Optional[TransferTypeEnum] = Field(default=None)
    sip_refer_play_dialtone: Optional[bool] = Field(
        default=None,
        description="When True, a ringing tone is played on the original call leg while a SIP REFER transfer completes. The tone is carried over RTP to the SIP peer executing the REFER, so disable this if the receiving system (e.g. an SBC or contact center) should not hear it. When disabled the caller hears silence until the transfer completes. SIP REFER transfers only.",
    )
    uui: Optional[UuiTransferConfig] = Field(
        default=None,
        description="User-to-User Information (RFC 7433) to attach to SIP REFER transfers. Carries call context such as CRM identifiers or escalation reason across the transfer boundary.",
    )
    post_dial_digits: Optional[WorkflowPhoneNumberNodeModelInputPostDialDigits] = Field(
        default=None,
        description="DTMF digits to send after call connects (e.g., 'ww1234' for extension). Can be either a static value or a dynamic variable reference. Use 'w' for 0.5s pause. Only supported for Twilio transfers.",
    )
    type: Optional[WorkflowPhoneNumberNodeModelInputType] = Field(default=None)
    label: Optional[str] = Field(
        default=None,
        description="Human-readable label for the node used throughout the UI.",
    )
    position: Optional[PositionInput] = Field(default=None)
    edge_order: Optional[List[str]] = Field(
        default=None,
        description="The ids of outgoing edges in the order they should be evaluated.",
    )
    provider_configs: Optional[
        List[WorkflowPhoneNumberNodeModelInputProviderConfigsItem]
    ] = Field(
        default=None,
        description="Per-provider transfer configuration. Mutually exclusive with a non-empty `transfer_destination`: when present, the configuration matching the call's telephony provider is executed and the legacy transfer fields are ignored.",
    )
