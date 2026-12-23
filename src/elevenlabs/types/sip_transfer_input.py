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
from .sip_cold_conference_transfer_config_input import (
    SipColdConferenceTransferConfigInput,
)
from .sip_cold_refer_transfer_config_input import SipColdReferTransferConfigInput

SipTransferInputType = typing.Union[typing.Literal["sip_trunk"], typing.Any]


# fernMode variant type for a shared-component member of SipTransferInputConfig
class SipTransferInputConfig_SipColdConferenceTransfer(
    SipColdConferenceTransferConfigInput
):
    type: Literal["sip_cold_conference_transfer"] = Field(
        default="sip_cold_conference_transfer"
    )


# fernMode variant type for a shared-component member of SipTransferInputConfig
class SipTransferInputConfig_SipColdReferTransfer(SipColdReferTransferConfigInput):
    type: Literal["sip_cold_refer_transfer"] = Field(default="sip_cold_refer_transfer")


# Union type for SipTransferInputConfig
# Pydantic selects the member by the value of its "type" field
SipTransferInputConfig = Annotated[
    Union[
        SipTransferInputConfig_SipColdConferenceTransfer,
        SipTransferInputConfig_SipColdReferTransfer,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of SipTransferInputConfig
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

SipTransferInputConfig_adapter: TypeAdapter[Any] = TypeAdapter(SipTransferInputConfig)


class SipTransferInput(BaseModel):
    """SipTransferInput

    :param type: type, defaults to None
    :type type: SipTransferInputType, optional
    :param config: config
    :type config: SipTransferInputConfig
    """

    type: Optional[SipTransferInputType] = Field(default=None)
    config: SipTransferInputConfig
