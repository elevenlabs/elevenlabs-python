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
from .position_output import PositionOutput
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
from .twilio_transfer_output import TwilioTransferOutput
from .sip_transfer_output import SipTransferOutput
from .exotel_transfer_output import ExotelTransferOutput


# fernMode variant type for a shared-component member of WorkflowPhoneNumberNodeModelOutputCustomSipHeadersItem
class WorkflowPhoneNumberNodeModelOutputCustomSipHeadersItem_Static(CustomSipHeader):
    type: Literal["static"] = Field(default="static")


# fernMode variant type for a shared-component member of WorkflowPhoneNumberNodeModelOutputCustomSipHeadersItem
class WorkflowPhoneNumberNodeModelOutputCustomSipHeadersItem_Dynamic(
    CustomSipHeaderWithDynamicVariable
):
    type: Literal["dynamic"] = Field(default="dynamic")


# Union type for WorkflowPhoneNumberNodeModelOutputCustomSipHeadersItem
# Pydantic selects the member by the value of its "type" field
WorkflowPhoneNumberNodeModelOutputCustomSipHeadersItem = Annotated[
    Union[
        WorkflowPhoneNumberNodeModelOutputCustomSipHeadersItem_Static,
        WorkflowPhoneNumberNodeModelOutputCustomSipHeadersItem_Dynamic,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of WorkflowPhoneNumberNodeModelOutputCustomSipHeadersItem
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

WorkflowPhoneNumberNodeModelOutputCustomSipHeadersItem_adapter: TypeAdapter[Any] = (
    TypeAdapter(WorkflowPhoneNumberNodeModelOutputCustomSipHeadersItem)
)


# fernMode variant type for a shared-component member of WorkflowPhoneNumberNodeModelOutputTransferDestination
class WorkflowPhoneNumberNodeModelOutputTransferDestination_Phone(
    PhoneNumberTransferDestination
):
    type: Literal["phone"] = Field(default="phone")


# fernMode variant type for a shared-component member of WorkflowPhoneNumberNodeModelOutputTransferDestination
class WorkflowPhoneNumberNodeModelOutputTransferDestination_SipUri(
    SipUriTransferDestination
):
    type: Literal["sip_uri"] = Field(default="sip_uri")


# fernMode variant type for a shared-component member of WorkflowPhoneNumberNodeModelOutputTransferDestination
class WorkflowPhoneNumberNodeModelOutputTransferDestination_PhoneDynamicVariable(
    PhoneNumberDynamicVariableTransferDestination
):
    type: Literal["phone_dynamic_variable"] = Field(default="phone_dynamic_variable")


# fernMode variant type for a shared-component member of WorkflowPhoneNumberNodeModelOutputTransferDestination
class WorkflowPhoneNumberNodeModelOutputTransferDestination_SipUriDynamicVariable(
    SipUriDynamicVariableTransferDestination
):
    type: Literal["sip_uri_dynamic_variable"] = Field(
        default="sip_uri_dynamic_variable"
    )


# Union type for WorkflowPhoneNumberNodeModelOutputTransferDestination
# Pydantic selects the member by the value of its "type" field
WorkflowPhoneNumberNodeModelOutputTransferDestination = Annotated[
    Union[
        WorkflowPhoneNumberNodeModelOutputTransferDestination_Phone,
        WorkflowPhoneNumberNodeModelOutputTransferDestination_SipUri,
        WorkflowPhoneNumberNodeModelOutputTransferDestination_PhoneDynamicVariable,
        WorkflowPhoneNumberNodeModelOutputTransferDestination_SipUriDynamicVariable,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of WorkflowPhoneNumberNodeModelOutputTransferDestination
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

WorkflowPhoneNumberNodeModelOutputTransferDestination_adapter: TypeAdapter[Any] = (
    TypeAdapter(WorkflowPhoneNumberNodeModelOutputTransferDestination)
)


# fernMode variant type for a shared-component member of WorkflowPhoneNumberNodeModelOutputPostDialDigits
class WorkflowPhoneNumberNodeModelOutputPostDialDigits_Static(PostDialDigitsStatic):
    type: Literal["static"] = Field(default="static")


# fernMode variant type for a shared-component member of WorkflowPhoneNumberNodeModelOutputPostDialDigits
class WorkflowPhoneNumberNodeModelOutputPostDialDigits_Dynamic(
    PostDialDigitsDynamicVariable
):
    type: Literal["dynamic"] = Field(default="dynamic")


# Union type for WorkflowPhoneNumberNodeModelOutputPostDialDigits
# Pydantic selects the member by the value of its "type" field
WorkflowPhoneNumberNodeModelOutputPostDialDigits = Annotated[
    Union[
        WorkflowPhoneNumberNodeModelOutputPostDialDigits_Static,
        WorkflowPhoneNumberNodeModelOutputPostDialDigits_Dynamic,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of WorkflowPhoneNumberNodeModelOutputPostDialDigits
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

WorkflowPhoneNumberNodeModelOutputPostDialDigits_adapter: TypeAdapter[Any] = (
    TypeAdapter(WorkflowPhoneNumberNodeModelOutputPostDialDigits)
)


WorkflowPhoneNumberNodeModelOutputType = typing.Union[
    typing.Literal["phone_number"], typing.Any
]


# fernMode variant type for a shared-component member of WorkflowPhoneNumberNodeModelOutputProviderConfigsItem
class WorkflowPhoneNumberNodeModelOutputProviderConfigsItem_Twilio(
    TwilioTransferOutput
):
    type: Literal["twilio"] = Field(default="twilio")


# fernMode variant type for a shared-component member of WorkflowPhoneNumberNodeModelOutputProviderConfigsItem
class WorkflowPhoneNumberNodeModelOutputProviderConfigsItem_SipTrunk(SipTransferOutput):
    type: Literal["sip_trunk"] = Field(default="sip_trunk")


# fernMode variant type for a shared-component member of WorkflowPhoneNumberNodeModelOutputProviderConfigsItem
class WorkflowPhoneNumberNodeModelOutputProviderConfigsItem_Exotel(
    ExotelTransferOutput
):
    type: Literal["exotel"] = Field(default="exotel")


# Union type for WorkflowPhoneNumberNodeModelOutputProviderConfigsItem
# Pydantic selects the member by the value of its "type" field
WorkflowPhoneNumberNodeModelOutputProviderConfigsItem = Annotated[
    Union[
        WorkflowPhoneNumberNodeModelOutputProviderConfigsItem_Twilio,
        WorkflowPhoneNumberNodeModelOutputProviderConfigsItem_SipTrunk,
        WorkflowPhoneNumberNodeModelOutputProviderConfigsItem_Exotel,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of WorkflowPhoneNumberNodeModelOutputProviderConfigsItem
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

WorkflowPhoneNumberNodeModelOutputProviderConfigsItem_adapter: TypeAdapter[Any] = (
    TypeAdapter(WorkflowPhoneNumberNodeModelOutputProviderConfigsItem)
)


class WorkflowPhoneNumberNodeModelOutput(BaseModel):
    """WorkflowPhoneNumberNodeModelOutput

    :param custom_sip_headers: Custom SIP headers to include when transferring the call. Each header can be either a static value or a dynamic variable reference.
    :type custom_sip_headers: List[WorkflowPhoneNumberNodeModelOutputCustomSipHeadersItem]
    :param transfer_destination: transfer_destination
    :type transfer_destination: WorkflowPhoneNumberNodeModelOutputTransferDestination
    :param transfer_type: transfer_type
    :type transfer_type: TransferTypeEnum
    :param sip_refer_play_dialtone: When True, a ringing tone is played on the original call leg while a SIP REFER transfer completes. The tone is carried over RTP to the SIP peer executing the REFER, so disable this if the receiving system (e.g. an SBC or contact center) should not hear it. When disabled the caller hears silence until the transfer completes. SIP REFER transfers only.
    :type sip_refer_play_dialtone: bool
    :param uui: User-to-User Information (RFC 7433) to attach to SIP REFER transfers. Carries call context such as CRM identifiers or escalation reason across the transfer boundary.
    :type uui: UuiTransferConfig
    :param post_dial_digits: DTMF digits to send after call connects (e.g., 'ww1234' for extension). Can be either a static value or a dynamic variable reference. Use 'w' for 0.5s pause. Only supported for Twilio transfers.
    :type post_dial_digits: WorkflowPhoneNumberNodeModelOutputPostDialDigits
    :param type: type
    :type type: WorkflowPhoneNumberNodeModelOutputType
    :param label: Human-readable label for the node used throughout the UI.
    :type label: str
    :param position: position
    :type position: PositionOutput
    :param edge_order: The ids of outgoing edges in the order they should be evaluated.
    :type edge_order: List[str]
    :param provider_configs: Per-provider transfer configuration. Mutually exclusive with a non-empty `transfer_destination`: when present, the configuration matching the call's telephony provider is executed and the legacy transfer fields are ignored.
    :type provider_configs: List[WorkflowPhoneNumberNodeModelOutputProviderConfigsItem]
    """

    custom_sip_headers: List[WorkflowPhoneNumberNodeModelOutputCustomSipHeadersItem] = (
        Field(
            description="Custom SIP headers to include when transferring the call. Each header can be either a static value or a dynamic variable reference."
        )
    )
    transfer_destination: WorkflowPhoneNumberNodeModelOutputTransferDestination
    transfer_type: TransferTypeEnum
    sip_refer_play_dialtone: bool = Field(
        description="When True, a ringing tone is played on the original call leg while a SIP REFER transfer completes. The tone is carried over RTP to the SIP peer executing the REFER, so disable this if the receiving system (e.g. an SBC or contact center) should not hear it. When disabled the caller hears silence until the transfer completes. SIP REFER transfers only."
    )
    uui: UuiTransferConfig = Field(
        description="User-to-User Information (RFC 7433) to attach to SIP REFER transfers. Carries call context such as CRM identifiers or escalation reason across the transfer boundary."
    )
    post_dial_digits: Optional[WorkflowPhoneNumberNodeModelOutputPostDialDigits] = (
        Field(
            description="DTMF digits to send after call connects (e.g., 'ww1234' for extension). Can be either a static value or a dynamic variable reference. Use 'w' for 0.5s pause. Only supported for Twilio transfers."
        )
    )
    type: WorkflowPhoneNumberNodeModelOutputType = Field(default="phone_number")
    label: Optional[str] = Field(
        description="Human-readable label for the node used throughout the UI."
    )
    position: PositionOutput
    edge_order: List[str] = Field(
        description="The ids of outgoing edges in the order they should be evaluated."
    )
    provider_configs: List[WorkflowPhoneNumberNodeModelOutputProviderConfigsItem] = (
        Field(
            description="Per-provider transfer configuration. Mutually exclusive with a non-empty `transfer_destination`: when present, the configuration matching the call's telephony provider is executed and the legacy transfer fields are ignored."
        )
    )
