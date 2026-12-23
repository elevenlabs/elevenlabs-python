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
from .sip_cold_conference_transfer_config_output import (
    SipColdConferenceTransferConfigOutput,
)
from .sip_cold_refer_transfer_config_output import SipColdReferTransferConfigOutput

SipTransferOutputType = typing.Union[typing.Literal["sip_trunk"], typing.Any]


# fernMode variant type for a shared-component member of SipTransferOutputConfig
class SipTransferOutputConfig_SipColdConferenceTransfer(
    SipColdConferenceTransferConfigOutput
):
    type: Literal["sip_cold_conference_transfer"] = Field(
        default="sip_cold_conference_transfer"
    )


# fernMode variant type for a shared-component member of SipTransferOutputConfig
class SipTransferOutputConfig_SipColdReferTransfer(SipColdReferTransferConfigOutput):
    type: Literal["sip_cold_refer_transfer"] = Field(default="sip_cold_refer_transfer")


# Union type for SipTransferOutputConfig
# Pydantic selects the member by the value of its "type" field
SipTransferOutputConfig = Annotated[
    Union[
        SipTransferOutputConfig_SipColdConferenceTransfer,
        SipTransferOutputConfig_SipColdReferTransfer,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of SipTransferOutputConfig
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

SipTransferOutputConfig_adapter: TypeAdapter[Any] = TypeAdapter(SipTransferOutputConfig)


class SipTransferOutput(BaseModel):
    """SipTransferOutput

    :param type: type
    :type type: SipTransferOutputType
    :param config: config
    :type config: SipTransferOutputConfig
    """

    type: SipTransferOutputType = Field(default="sip_trunk")
    config: SipTransferOutputConfig
