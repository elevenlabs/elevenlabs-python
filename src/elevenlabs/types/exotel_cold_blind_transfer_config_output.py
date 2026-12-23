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
from .phone_destination_output import PhoneDestinationOutput
from .phone_dynamic_variable_destination_output import (
    PhoneDynamicVariableDestinationOutput,
)


# fernMode variant type for a shared-component member of ExotelColdBlindTransferConfigOutputTransferDestination
class ExotelColdBlindTransferConfigOutputTransferDestination_Phone(
    PhoneDestinationOutput
):
    type: Literal["phone"] = Field(default="phone")


# fernMode variant type for a shared-component member of ExotelColdBlindTransferConfigOutputTransferDestination
class ExotelColdBlindTransferConfigOutputTransferDestination_PhoneDynamicVariable(
    PhoneDynamicVariableDestinationOutput
):
    type: Literal["phone_dynamic_variable"] = Field(default="phone_dynamic_variable")


# Union type for ExotelColdBlindTransferConfigOutputTransferDestination
# Pydantic selects the member by the value of its "type" field
ExotelColdBlindTransferConfigOutputTransferDestination = Annotated[
    Union[
        ExotelColdBlindTransferConfigOutputTransferDestination_Phone,
        ExotelColdBlindTransferConfigOutputTransferDestination_PhoneDynamicVariable,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of ExotelColdBlindTransferConfigOutputTransferDestination
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

ExotelColdBlindTransferConfigOutputTransferDestination_adapter: TypeAdapter[Any] = (
    TypeAdapter(ExotelColdBlindTransferConfigOutputTransferDestination)
)


ExotelColdBlindTransferConfigOutputType = typing.Union[
    typing.Literal["exotel_cold_blind_transfer"], typing.Any
]


class ExotelColdBlindTransferConfigOutput(BaseModel):
    """ExotelColdBlindTransferConfigOutput

    :param transfer_destination: transfer_destination
    :type transfer_destination: ExotelColdBlindTransferConfigOutputTransferDestination
    :param type: type
    :type type: ExotelColdBlindTransferConfigOutputType
    """

    transfer_destination: ExotelColdBlindTransferConfigOutputTransferDestination
    type: ExotelColdBlindTransferConfigOutputType = Field(
        default="exotel_cold_blind_transfer"
    )
