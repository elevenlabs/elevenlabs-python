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
from .permitted_exotel_cold_blind_transfer_config import (
    PermittedExotelColdBlindTransferConfig,
)
from .permitted_exotel_warm_transfer_config import PermittedExotelWarmTransferConfig

PermittedExotelTransferType = typing.Union[typing.Literal["exotel"], typing.Any]


# fernMode variant type for a shared-component member of PermittedExotelTransferConfig
class PermittedExotelTransferConfig_ExotelColdBlindTransfer(
    PermittedExotelColdBlindTransferConfig
):
    type: Literal["exotel_cold_blind_transfer"] = Field(
        default="exotel_cold_blind_transfer"
    )


# fernMode variant type for a shared-component member of PermittedExotelTransferConfig
class PermittedExotelTransferConfig_ExotelWarmTransfer(
    PermittedExotelWarmTransferConfig
):
    type: Literal["exotel_warm_transfer"] = Field(default="exotel_warm_transfer")


# Union type for PermittedExotelTransferConfig
# Pydantic selects the member by the value of its "type" field
PermittedExotelTransferConfig = Annotated[
    Union[
        PermittedExotelTransferConfig_ExotelColdBlindTransfer,
        PermittedExotelTransferConfig_ExotelWarmTransfer,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of PermittedExotelTransferConfig
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedExotelTransferConfig_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedExotelTransferConfig
)


class PermittedExotelTransfer(BaseModel):
    """PermittedExotelTransfer

    :param type: type
    :type type: PermittedExotelTransferType
    :param config: config
    :type config: PermittedExotelTransferConfig
    """

    type: PermittedExotelTransferType = Field(default="exotel")
    config: PermittedExotelTransferConfig
