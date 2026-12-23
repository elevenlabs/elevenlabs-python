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
from .phone_dynamic_variable_destination_output import (
    PhoneDynamicVariableDestinationOutput,
)


# fernMode variant type for a shared-component member of CustomSipHeaders12
class CustomSipHeaders12_Static(CustomSipHeader):
    type: Literal["static"] = Field(default="static")


# fernMode variant type for a shared-component member of CustomSipHeaders12
class CustomSipHeaders12_Dynamic(CustomSipHeaderWithDynamicVariable):
    type: Literal["dynamic"] = Field(default="dynamic")


# Union type for CustomSipHeaders12
# Pydantic selects the member by the value of its "type" field
CustomSipHeaders12 = Annotated[
    Union[CustomSipHeaders12_Static, CustomSipHeaders12_Dynamic],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of CustomSipHeaders12
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

CustomSipHeaders12_adapter: TypeAdapter[Any] = TypeAdapter(CustomSipHeaders12)


# Union type for PermittedSipColdConferenceTransferConfigCustomSipHeaders
# Pydantic will attempt to validate against each type in order
PermittedSipColdConferenceTransferConfigCustomSipHeaders = Union[
    List[CustomSipHeaders12], Withheld
]
# TypeAdapter for runtime validation of PermittedSipColdConferenceTransferConfigCustomSipHeaders
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedSipColdConferenceTransferConfigCustomSipHeaders_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedSipColdConferenceTransferConfigCustomSipHeaders)
)


# fernMode variant type for a shared-component member of TransferDestination14
class TransferDestination14_Phone(PhoneDestinationOutput):
    type: Literal["phone"] = Field(default="phone")


# fernMode variant type for a shared-component member of TransferDestination14
class TransferDestination14_PhoneDynamicVariable(PhoneDynamicVariableDestinationOutput):
    type: Literal["phone_dynamic_variable"] = Field(default="phone_dynamic_variable")


# Union type for TransferDestination14
# Pydantic selects the member by the value of its "type" field
TransferDestination14 = Annotated[
    Union[TransferDestination14_Phone, TransferDestination14_PhoneDynamicVariable],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of TransferDestination14
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

TransferDestination14_adapter: TypeAdapter[Any] = TypeAdapter(TransferDestination14)


# Union type for PermittedSipColdConferenceTransferConfigTransferDestination
# Pydantic will attempt to validate against each type in order
PermittedSipColdConferenceTransferConfigTransferDestination = Union[
    PhoneDestinationOutput, PhoneDynamicVariableDestinationOutput, Withheld
]
# TypeAdapter for runtime validation of PermittedSipColdConferenceTransferConfigTransferDestination
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedSipColdConferenceTransferConfigTransferDestination_adapter: TypeAdapter[
    Any
] = TypeAdapter(PermittedSipColdConferenceTransferConfigTransferDestination)


PermittedSipColdConferenceTransferConfigType = typing.Union[
    typing.Literal["sip_cold_conference_transfer"], typing.Any
]


class PermittedSipColdConferenceTransferConfig(BaseModel):
    """PermittedSipColdConferenceTransferConfig

    :param custom_sip_headers: Custom SIP headers to include when transferring the call. Each header can be either a static value or a dynamic variable reference.
    :type custom_sip_headers: PermittedSipColdConferenceTransferConfigCustomSipHeaders
    :param transfer_destination: transfer_destination
    :type transfer_destination: PermittedSipColdConferenceTransferConfigTransferDestination
    :param type: type
    :type type: PermittedSipColdConferenceTransferConfigType
    """

    custom_sip_headers: PermittedSipColdConferenceTransferConfigCustomSipHeaders = Field(
        description="Custom SIP headers to include when transferring the call. Each header can be either a static value or a dynamic variable reference."
    )
    transfer_destination: PermittedSipColdConferenceTransferConfigTransferDestination
    type: PermittedSipColdConferenceTransferConfigType = Field(
        default="sip_cold_conference_transfer"
    )
