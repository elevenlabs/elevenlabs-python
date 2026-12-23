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
from .twilio_warm_conference_transfer_config_output import (
    TwilioWarmConferenceTransferConfigOutput,
)
from .twilio_cold_blind_transfer_config_output import (
    TwilioColdBlindTransferConfigOutput,
)

TwilioTransferOutputType = typing.Union[typing.Literal["twilio"], typing.Any]


# fernMode variant type for a shared-component member of TwilioTransferOutputConfig
class TwilioTransferOutputConfig_TwilioWarmConferenceTransfer(
    TwilioWarmConferenceTransferConfigOutput
):
    type: Literal["twilio_warm_conference_transfer"] = Field(
        default="twilio_warm_conference_transfer"
    )


# fernMode variant type for a shared-component member of TwilioTransferOutputConfig
class TwilioTransferOutputConfig_TwilioColdBlindTransfer(
    TwilioColdBlindTransferConfigOutput
):
    type: Literal["twilio_cold_blind_transfer"] = Field(
        default="twilio_cold_blind_transfer"
    )


# Union type for TwilioTransferOutputConfig
# Pydantic selects the member by the value of its "type" field
TwilioTransferOutputConfig = Annotated[
    Union[
        TwilioTransferOutputConfig_TwilioWarmConferenceTransfer,
        TwilioTransferOutputConfig_TwilioColdBlindTransfer,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of TwilioTransferOutputConfig
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

TwilioTransferOutputConfig_adapter: TypeAdapter[Any] = TypeAdapter(
    TwilioTransferOutputConfig
)


class TwilioTransferOutput(BaseModel):
    """TwilioTransferOutput

    :param type: type
    :type type: TwilioTransferOutputType
    :param config: config
    :type config: TwilioTransferOutputConfig
    """

    type: TwilioTransferOutputType = Field(default="twilio")
    config: TwilioTransferOutputConfig
