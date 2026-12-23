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
from .permitted_sip_cold_conference_transfer_config import (
    PermittedSipColdConferenceTransferConfig,
)
from .permitted_sip_cold_refer_transfer_config import (
    PermittedSipColdReferTransferConfig,
)

PermittedSipTransferType = typing.Union[typing.Literal["sip_trunk"], typing.Any]


# fernMode variant type for a shared-component member of PermittedSipTransferConfig
class PermittedSipTransferConfig_SipColdConferenceTransfer(
    PermittedSipColdConferenceTransferConfig
):
    type: Literal["sip_cold_conference_transfer"] = Field(
        default="sip_cold_conference_transfer"
    )


# fernMode variant type for a shared-component member of PermittedSipTransferConfig
class PermittedSipTransferConfig_SipColdReferTransfer(
    PermittedSipColdReferTransferConfig
):
    type: Literal["sip_cold_refer_transfer"] = Field(default="sip_cold_refer_transfer")


# Union type for PermittedSipTransferConfig
# Pydantic selects the member by the value of its "type" field
PermittedSipTransferConfig = Annotated[
    Union[
        PermittedSipTransferConfig_SipColdConferenceTransfer,
        PermittedSipTransferConfig_SipColdReferTransfer,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of PermittedSipTransferConfig
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedSipTransferConfig_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedSipTransferConfig
)


class PermittedSipTransfer(BaseModel):
    """PermittedSipTransfer

    :param type: type
    :type type: PermittedSipTransferType
    :param config: config
    :type config: PermittedSipTransferConfig
    """

    type: PermittedSipTransferType = Field(default="sip_trunk")
    config: PermittedSipTransferConfig
