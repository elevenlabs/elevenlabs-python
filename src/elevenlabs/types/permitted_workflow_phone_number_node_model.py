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
from .phone_number_transfer_destination import PhoneNumberTransferDestination
from .sip_uri_transfer_destination import SipUriTransferDestination
from .phone_number_dynamic_variable_transfer_destination import (
    PhoneNumberDynamicVariableTransferDestination,
)
from .sip_uri_dynamic_variable_transfer_destination import (
    SipUriDynamicVariableTransferDestination,
)
from .transfer_type_enum import TransferTypeEnum
from .uui_transfer_config import UuiTransferConfig
from .post_dial_digits_static import PostDialDigitsStatic
from .post_dial_digits_dynamic_variable import PostDialDigitsDynamicVariable
from .permitted_position import PermittedPosition
from .permitted_twilio_transfer import PermittedTwilioTransfer
from .permitted_sip_transfer import PermittedSipTransfer
from .permitted_exotel_transfer import PermittedExotelTransfer


# fernMode variant type for a shared-component member of CustomSipHeaders14
class CustomSipHeaders14_Static(CustomSipHeader):
    type: Literal["static"] = Field(default="static")


# fernMode variant type for a shared-component member of CustomSipHeaders14
class CustomSipHeaders14_Dynamic(CustomSipHeaderWithDynamicVariable):
    type: Literal["dynamic"] = Field(default="dynamic")


# Union type for CustomSipHeaders14
# Pydantic selects the member by the value of its "type" field
CustomSipHeaders14 = Annotated[
    Union[CustomSipHeaders14_Static, CustomSipHeaders14_Dynamic],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of CustomSipHeaders14
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

CustomSipHeaders14_adapter: TypeAdapter[Any] = TypeAdapter(CustomSipHeaders14)


# Union type for PermittedWorkflowPhoneNumberNodeModelCustomSipHeaders
# Pydantic will attempt to validate against each type in order
PermittedWorkflowPhoneNumberNodeModelCustomSipHeaders = Union[
    List[CustomSipHeaders14], Withheld
]
# TypeAdapter for runtime validation of PermittedWorkflowPhoneNumberNodeModelCustomSipHeaders
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowPhoneNumberNodeModelCustomSipHeaders_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedWorkflowPhoneNumberNodeModelCustomSipHeaders)
)


# fernMode variant type for a shared-component member of TransferDestination18
class TransferDestination18_Phone(PhoneNumberTransferDestination):
    type: Literal["phone"] = Field(default="phone")


# fernMode variant type for a shared-component member of TransferDestination18
class TransferDestination18_SipUri(SipUriTransferDestination):
    type: Literal["sip_uri"] = Field(default="sip_uri")


# fernMode variant type for a shared-component member of TransferDestination18
class TransferDestination18_PhoneDynamicVariable(
    PhoneNumberDynamicVariableTransferDestination
):
    type: Literal["phone_dynamic_variable"] = Field(default="phone_dynamic_variable")


# fernMode variant type for a shared-component member of TransferDestination18
class TransferDestination18_SipUriDynamicVariable(
    SipUriDynamicVariableTransferDestination
):
    type: Literal["sip_uri_dynamic_variable"] = Field(
        default="sip_uri_dynamic_variable"
    )


# Union type for TransferDestination18
# Pydantic selects the member by the value of its "type" field
TransferDestination18 = Annotated[
    Union[
        TransferDestination18_Phone,
        TransferDestination18_SipUri,
        TransferDestination18_PhoneDynamicVariable,
        TransferDestination18_SipUriDynamicVariable,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of TransferDestination18
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

TransferDestination18_adapter: TypeAdapter[Any] = TypeAdapter(TransferDestination18)


# Union type for PermittedWorkflowPhoneNumberNodeModelTransferDestination
# Pydantic will attempt to validate against each type in order
PermittedWorkflowPhoneNumberNodeModelTransferDestination = Union[
    PhoneNumberTransferDestination,
    SipUriTransferDestination,
    PhoneNumberDynamicVariableTransferDestination,
    SipUriDynamicVariableTransferDestination,
    Withheld,
]
# TypeAdapter for runtime validation of PermittedWorkflowPhoneNumberNodeModelTransferDestination
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowPhoneNumberNodeModelTransferDestination_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedWorkflowPhoneNumberNodeModelTransferDestination)
)


# Union type for PermittedWorkflowPhoneNumberNodeModelTransferType
# Pydantic will attempt to validate against each type in order
PermittedWorkflowPhoneNumberNodeModelTransferType = Union[str, Withheld]
# TypeAdapter for runtime validation of PermittedWorkflowPhoneNumberNodeModelTransferType
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowPhoneNumberNodeModelTransferType_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedWorkflowPhoneNumberNodeModelTransferType)
)


# Union type for PermittedWorkflowPhoneNumberNodeModelSipReferPlayDialtone
# Pydantic will attempt to validate against each type in order
PermittedWorkflowPhoneNumberNodeModelSipReferPlayDialtone = Union[bool, Withheld]
# TypeAdapter for runtime validation of PermittedWorkflowPhoneNumberNodeModelSipReferPlayDialtone
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowPhoneNumberNodeModelSipReferPlayDialtone_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedWorkflowPhoneNumberNodeModelSipReferPlayDialtone)
)


# Union type for PermittedWorkflowPhoneNumberNodeModelUui
# Pydantic will attempt to validate against each type in order
PermittedWorkflowPhoneNumberNodeModelUui = Union[UuiTransferConfig, Withheld]
# TypeAdapter for runtime validation of PermittedWorkflowPhoneNumberNodeModelUui
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowPhoneNumberNodeModelUui_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedWorkflowPhoneNumberNodeModelUui
)


# fernMode variant type for a shared-component member of PostDialDigits14
class PostDialDigits14_Static(PostDialDigitsStatic):
    type: Literal["static"] = Field(default="static")


# fernMode variant type for a shared-component member of PostDialDigits14
class PostDialDigits14_Dynamic(PostDialDigitsDynamicVariable):
    type: Literal["dynamic"] = Field(default="dynamic")


# Union type for PostDialDigits14
# Pydantic selects the member by the value of its "type" field
PostDialDigits14 = Annotated[
    Union[PostDialDigits14_Static, PostDialDigits14_Dynamic],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of PostDialDigits14
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PostDialDigits14_adapter: TypeAdapter[Any] = TypeAdapter(PostDialDigits14)


# Union type for PermittedWorkflowPhoneNumberNodeModelPostDialDigits
# Pydantic will attempt to validate against each type in order
PermittedWorkflowPhoneNumberNodeModelPostDialDigits = Union[
    PostDialDigitsStatic, PostDialDigitsDynamicVariable, Withheld
]
# TypeAdapter for runtime validation of PermittedWorkflowPhoneNumberNodeModelPostDialDigits
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowPhoneNumberNodeModelPostDialDigits_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedWorkflowPhoneNumberNodeModelPostDialDigits)
)


PermittedWorkflowPhoneNumberNodeModelType = typing.Union[
    typing.Literal["phone_number"], typing.Any
]

# Union type for PermittedWorkflowPhoneNumberNodeModelLabel
# Pydantic will attempt to validate against each type in order
PermittedWorkflowPhoneNumberNodeModelLabel = Union[str, Withheld]
# TypeAdapter for runtime validation of PermittedWorkflowPhoneNumberNodeModelLabel
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowPhoneNumberNodeModelLabel_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedWorkflowPhoneNumberNodeModelLabel
)


# Union type for PermittedWorkflowPhoneNumberNodeModelPosition
# Pydantic will attempt to validate against each type in order
PermittedWorkflowPhoneNumberNodeModelPosition = Union[PermittedPosition, Withheld]
# TypeAdapter for runtime validation of PermittedWorkflowPhoneNumberNodeModelPosition
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowPhoneNumberNodeModelPosition_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedWorkflowPhoneNumberNodeModelPosition
)


# Union type for PermittedWorkflowPhoneNumberNodeModelEdgeOrder
# Pydantic will attempt to validate against each type in order
PermittedWorkflowPhoneNumberNodeModelEdgeOrder = Union[List[str], Withheld]
# TypeAdapter for runtime validation of PermittedWorkflowPhoneNumberNodeModelEdgeOrder
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowPhoneNumberNodeModelEdgeOrder_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedWorkflowPhoneNumberNodeModelEdgeOrder
)


# fernMode variant type for a shared-component member of ProviderConfigsZeroItem
class ProviderConfigsZeroItem_Twilio(PermittedTwilioTransfer):
    type: Literal["twilio"] = Field(default="twilio")


# fernMode variant type for a shared-component member of ProviderConfigsZeroItem
class ProviderConfigsZeroItem_SipTrunk(PermittedSipTransfer):
    type: Literal["sip_trunk"] = Field(default="sip_trunk")


# fernMode variant type for a shared-component member of ProviderConfigsZeroItem
class ProviderConfigsZeroItem_Exotel(PermittedExotelTransfer):
    type: Literal["exotel"] = Field(default="exotel")


# Union type for ProviderConfigsZeroItem
# Pydantic selects the member by the value of its "type" field
ProviderConfigsZeroItem = Annotated[
    Union[
        ProviderConfigsZeroItem_Twilio,
        ProviderConfigsZeroItem_SipTrunk,
        ProviderConfigsZeroItem_Exotel,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of ProviderConfigsZeroItem
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

ProviderConfigsZeroItem_adapter: TypeAdapter[Any] = TypeAdapter(ProviderConfigsZeroItem)


# Union type for PermittedWorkflowPhoneNumberNodeModelProviderConfigs
# Pydantic will attempt to validate against each type in order
PermittedWorkflowPhoneNumberNodeModelProviderConfigs = Union[
    List[ProviderConfigsZeroItem], Withheld
]
# TypeAdapter for runtime validation of PermittedWorkflowPhoneNumberNodeModelProviderConfigs
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowPhoneNumberNodeModelProviderConfigs_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedWorkflowPhoneNumberNodeModelProviderConfigs)
)


class PermittedWorkflowPhoneNumberNodeModel(BaseModel):
    """PermittedWorkflowPhoneNumberNodeModel

    :param custom_sip_headers: Custom SIP headers to include when transferring the call. Each header can be either a static value or a dynamic variable reference.
    :type custom_sip_headers: PermittedWorkflowPhoneNumberNodeModelCustomSipHeaders
    :param transfer_destination: transfer_destination
    :type transfer_destination: PermittedWorkflowPhoneNumberNodeModelTransferDestination
    :param transfer_type: transfer_type
    :type transfer_type: PermittedWorkflowPhoneNumberNodeModelTransferType
    :param sip_refer_play_dialtone: When True, a ringing tone is played on the original call leg while a SIP REFER transfer completes. The tone is carried over RTP to the SIP peer executing the REFER, so disable this if the receiving system (e.g. an SBC or contact center) should not hear it. When disabled the caller hears silence until the transfer completes. SIP REFER transfers only.
    :type sip_refer_play_dialtone: PermittedWorkflowPhoneNumberNodeModelSipReferPlayDialtone
    :param uui: User-to-User Information (RFC 7433) to attach to SIP REFER transfers. Carries call context such as CRM identifiers or escalation reason across the transfer boundary.
    :type uui: PermittedWorkflowPhoneNumberNodeModelUui
    :param post_dial_digits: DTMF digits to send after call connects (e.g., 'ww1234' for extension). Can be either a static value or a dynamic variable reference. Use 'w' for 0.5s pause. Only supported for Twilio transfers.
    :type post_dial_digits: PermittedWorkflowPhoneNumberNodeModelPostDialDigits
    :param type: type
    :type type: PermittedWorkflowPhoneNumberNodeModelType
    :param label: Human-readable label for the node used throughout the UI.
    :type label: PermittedWorkflowPhoneNumberNodeModelLabel
    :param position: Position of the node in the workflow.
    :type position: PermittedWorkflowPhoneNumberNodeModelPosition
    :param edge_order: The ids of outgoing edges in the order they should be evaluated.
    :type edge_order: PermittedWorkflowPhoneNumberNodeModelEdgeOrder
    :param provider_configs: Per-provider transfer configuration. Mutually exclusive with a non-empty `transfer_destination`: when present, the configuration matching the call's telephony provider is executed and the legacy transfer fields are ignored.
    :type provider_configs: PermittedWorkflowPhoneNumberNodeModelProviderConfigs
    """

    custom_sip_headers: PermittedWorkflowPhoneNumberNodeModelCustomSipHeaders = Field(
        description="Custom SIP headers to include when transferring the call. Each header can be either a static value or a dynamic variable reference."
    )
    transfer_destination: PermittedWorkflowPhoneNumberNodeModelTransferDestination
    transfer_type: PermittedWorkflowPhoneNumberNodeModelTransferType
    sip_refer_play_dialtone: PermittedWorkflowPhoneNumberNodeModelSipReferPlayDialtone = Field(
        description="When True, a ringing tone is played on the original call leg while a SIP REFER transfer completes. The tone is carried over RTP to the SIP peer executing the REFER, so disable this if the receiving system (e.g. an SBC or contact center) should not hear it. When disabled the caller hears silence until the transfer completes. SIP REFER transfers only."
    )
    uui: Optional[PermittedWorkflowPhoneNumberNodeModelUui] = Field(
        description="User-to-User Information (RFC 7433) to attach to SIP REFER transfers. Carries call context such as CRM identifiers or escalation reason across the transfer boundary."
    )
    post_dial_digits: Optional[PermittedWorkflowPhoneNumberNodeModelPostDialDigits] = (
        Field(
            description="DTMF digits to send after call connects (e.g., 'ww1234' for extension). Can be either a static value or a dynamic variable reference. Use 'w' for 0.5s pause. Only supported for Twilio transfers."
        )
    )
    type: PermittedWorkflowPhoneNumberNodeModelType = Field(default="phone_number")
    label: Optional[PermittedWorkflowPhoneNumberNodeModelLabel] = Field(
        description="Human-readable label for the node used throughout the UI."
    )
    position: PermittedWorkflowPhoneNumberNodeModelPosition = Field(
        description="Position of the node in the workflow."
    )
    edge_order: PermittedWorkflowPhoneNumberNodeModelEdgeOrder = Field(
        description="The ids of outgoing edges in the order they should be evaluated."
    )
    provider_configs: PermittedWorkflowPhoneNumberNodeModelProviderConfigs = Field(
        description="Per-provider transfer configuration. Mutually exclusive with a non-empty `transfer_destination`: when present, the configuration matching the call's telephony provider is executed and the legacy transfer fields are ignored."
    )
