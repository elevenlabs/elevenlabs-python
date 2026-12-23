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
from .twilio_warm_conference_transfer_config_input import (
    TwilioWarmConferenceTransferConfigInput,
)
from .twilio_cold_blind_transfer_config_input import TwilioColdBlindTransferConfigInput

TwilioTransferInputType = typing.Union[typing.Literal["twilio"], typing.Any]


# fernMode variant type for a shared-component member of TwilioTransferInputConfig
class TwilioTransferInputConfig_TwilioWarmConferenceTransfer(
    TwilioWarmConferenceTransferConfigInput
):
    type: Literal["twilio_warm_conference_transfer"] = Field(
        default="twilio_warm_conference_transfer"
    )


# fernMode variant type for a shared-component member of TwilioTransferInputConfig
class TwilioTransferInputConfig_TwilioColdBlindTransfer(
    TwilioColdBlindTransferConfigInput
):
    type: Literal["twilio_cold_blind_transfer"] = Field(
        default="twilio_cold_blind_transfer"
    )


# Union type for TwilioTransferInputConfig
# Pydantic selects the member by the value of its "type" field
TwilioTransferInputConfig = Annotated[
    Union[
        TwilioTransferInputConfig_TwilioWarmConferenceTransfer,
        TwilioTransferInputConfig_TwilioColdBlindTransfer,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of TwilioTransferInputConfig
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

TwilioTransferInputConfig_adapter: TypeAdapter[Any] = TypeAdapter(
    TwilioTransferInputConfig
)


class TwilioTransferInput(BaseModel):
    """TwilioTransferInput

    :param type: type, defaults to None
    :type type: TwilioTransferInputType, optional
    :param config: config
    :type config: TwilioTransferInputConfig
    """

    type: Optional[TwilioTransferInputType] = Field(default=None)
    config: TwilioTransferInputConfig
