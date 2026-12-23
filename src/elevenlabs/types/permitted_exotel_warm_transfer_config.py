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


# fernMode variant type for a shared-component member of TransferDestination17
class TransferDestination17_Phone(PhoneDestinationOutput):
    type: Literal["phone"] = Field(default="phone")


# fernMode variant type for a shared-component member of TransferDestination17
class TransferDestination17_PhoneDynamicVariable(PhoneDynamicVariableDestinationOutput):
    type: Literal["phone_dynamic_variable"] = Field(default="phone_dynamic_variable")


# Union type for TransferDestination17
# Pydantic selects the member by the value of its "type" field
TransferDestination17 = Annotated[
    Union[TransferDestination17_Phone, TransferDestination17_PhoneDynamicVariable],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of TransferDestination17
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

TransferDestination17_adapter: TypeAdapter[Any] = TypeAdapter(TransferDestination17)


# Union type for PermittedExotelWarmTransferConfigTransferDestination
# Pydantic will attempt to validate against each type in order
PermittedExotelWarmTransferConfigTransferDestination = Union[
    PhoneDestinationOutput, PhoneDynamicVariableDestinationOutput, Withheld
]
# TypeAdapter for runtime validation of PermittedExotelWarmTransferConfigTransferDestination
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedExotelWarmTransferConfigTransferDestination_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedExotelWarmTransferConfigTransferDestination)
)


PermittedExotelWarmTransferConfigType = typing.Union[
    typing.Literal["exotel_warm_transfer"], typing.Any
]


class PermittedExotelWarmTransferConfig(BaseModel):
    """PermittedExotelWarmTransferConfig

    :param transfer_destination: transfer_destination
    :type transfer_destination: PermittedExotelWarmTransferConfigTransferDestination
    :param type: type
    :type type: PermittedExotelWarmTransferConfigType
    """

    transfer_destination: PermittedExotelWarmTransferConfigTransferDestination
    type: PermittedExotelWarmTransferConfigType = Field(default="exotel_warm_transfer")
