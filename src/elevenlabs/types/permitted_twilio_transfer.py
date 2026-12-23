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
from .permitted_twilio_warm_conference_transfer_config import (
    PermittedTwilioWarmConferenceTransferConfig,
)
from .permitted_twilio_cold_blind_transfer_config import (
    PermittedTwilioColdBlindTransferConfig,
)

PermittedTwilioTransferType = typing.Union[typing.Literal["twilio"], typing.Any]


# fernMode variant type for a shared-component member of PermittedTwilioTransferConfig
class PermittedTwilioTransferConfig_TwilioWarmConferenceTransfer(
    PermittedTwilioWarmConferenceTransferConfig
):
    type: Literal["twilio_warm_conference_transfer"] = Field(
        default="twilio_warm_conference_transfer"
    )


# fernMode variant type for a shared-component member of PermittedTwilioTransferConfig
class PermittedTwilioTransferConfig_TwilioColdBlindTransfer(
    PermittedTwilioColdBlindTransferConfig
):
    type: Literal["twilio_cold_blind_transfer"] = Field(
        default="twilio_cold_blind_transfer"
    )


# Union type for PermittedTwilioTransferConfig
# Pydantic selects the member by the value of its "type" field
PermittedTwilioTransferConfig = Annotated[
    Union[
        PermittedTwilioTransferConfig_TwilioWarmConferenceTransfer,
        PermittedTwilioTransferConfig_TwilioColdBlindTransfer,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of PermittedTwilioTransferConfig
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedTwilioTransferConfig_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedTwilioTransferConfig
)


class PermittedTwilioTransfer(BaseModel):
    """PermittedTwilioTransfer

    :param type: type
    :type type: PermittedTwilioTransferType
    :param config: config
    :type config: PermittedTwilioTransferConfig
    """

    type: PermittedTwilioTransferType = Field(default="twilio")
    config: PermittedTwilioTransferConfig
