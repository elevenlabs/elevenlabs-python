from __future__ import annotations
import typing
from typing import Union
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Literal
from .utils.base_model import BaseModel
from .withheld import Withheld
from .phone_destination_output import PhoneDestinationOutput
from .phone_dynamic_variable_destination_output import (
    PhoneDynamicVariableDestinationOutput,
)


# fernMode variant type for a shared-component member of TransferDestination16
class TransferDestination16_Phone(PhoneDestinationOutput):
    type: Literal["phone"] = Field(default="phone")


# fernMode variant type for a shared-component member of TransferDestination16
class TransferDestination16_PhoneDynamicVariable(PhoneDynamicVariableDestinationOutput):
    type: Literal["phone_dynamic_variable"] = Field(default="phone_dynamic_variable")


# Union type for TransferDestination16
# Pydantic selects the member by the value of its "type" field
TransferDestination16 = Annotated[
    Union[TransferDestination16_Phone, TransferDestination16_PhoneDynamicVariable],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of TransferDestination16
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

TransferDestination16_adapter: TypeAdapter[Any] = TypeAdapter(TransferDestination16)


# Union type for PermittedExotelColdBlindTransferConfigTransferDestination
# Pydantic will attempt to validate against each type in order
PermittedExotelColdBlindTransferConfigTransferDestination = Union[
    PhoneDestinationOutput, PhoneDynamicVariableDestinationOutput, Withheld
]
# TypeAdapter for runtime validation of PermittedExotelColdBlindTransferConfigTransferDestination
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedExotelColdBlindTransferConfigTransferDestination_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedExotelColdBlindTransferConfigTransferDestination)
)


PermittedExotelColdBlindTransferConfigType = typing.Union[
    typing.Literal["exotel_cold_blind_transfer"], typing.Any
]


class PermittedExotelColdBlindTransferConfig(BaseModel):
    """PermittedExotelColdBlindTransferConfig

    :param transfer_destination: transfer_destination
    :type transfer_destination: PermittedExotelColdBlindTransferConfigTransferDestination
    :param type: type
    :type type: PermittedExotelColdBlindTransferConfigType
    """

    transfer_destination: PermittedExotelColdBlindTransferConfigTransferDestination
    type: PermittedExotelColdBlindTransferConfigType = Field(
        default="exotel_cold_blind_transfer"
    )
