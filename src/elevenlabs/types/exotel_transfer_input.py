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
from .exotel_cold_blind_transfer_config_input import ExotelColdBlindTransferConfigInput
from .exotel_warm_transfer_config_input import ExotelWarmTransferConfigInput

ExotelTransferInputType = typing.Union[typing.Literal["exotel"], typing.Any]


# fernMode variant type for a shared-component member of ExotelTransferInputConfig
class ExotelTransferInputConfig_ExotelColdBlindTransfer(
    ExotelColdBlindTransferConfigInput
):
    type: Literal["exotel_cold_blind_transfer"] = Field(
        default="exotel_cold_blind_transfer"
    )


# fernMode variant type for a shared-component member of ExotelTransferInputConfig
class ExotelTransferInputConfig_ExotelWarmTransfer(ExotelWarmTransferConfigInput):
    type: Literal["exotel_warm_transfer"] = Field(default="exotel_warm_transfer")


# Union type for ExotelTransferInputConfig
# Pydantic selects the member by the value of its "type" field
ExotelTransferInputConfig = Annotated[
    Union[
        ExotelTransferInputConfig_ExotelColdBlindTransfer,
        ExotelTransferInputConfig_ExotelWarmTransfer,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of ExotelTransferInputConfig
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

ExotelTransferInputConfig_adapter: TypeAdapter[Any] = TypeAdapter(
    ExotelTransferInputConfig
)


class ExotelTransferInput(BaseModel):
    """ExotelTransferInput

    :param type: type, defaults to None
    :type type: ExotelTransferInputType, optional
    :param config: config
    :type config: ExotelTransferInputConfig
    """

    type: Optional[ExotelTransferInputType] = Field(default=None)
    config: ExotelTransferInputConfig
