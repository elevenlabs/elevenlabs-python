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
from .whats_app_voice_config import WhatsAppVoiceConfig
from .whats_app_message_config import WhatsAppMessageConfig

WhatsAppChannelConfigChannel = typing.Union[typing.Literal["whatsapp"], typing.Any]


# fernMode variant type for a shared-component member of WhatsAppChannelConfigModeConfig
class WhatsAppChannelConfigModeConfig_Voice(WhatsAppVoiceConfig):
    mode: Literal["voice"] = Field(default="voice")


# fernMode variant type for a shared-component member of WhatsAppChannelConfigModeConfig
class WhatsAppChannelConfigModeConfig_Message(WhatsAppMessageConfig):
    mode: Literal["message"] = Field(default="message")


# Union type for WhatsAppChannelConfigModeConfig
# Pydantic selects the member by the value of its "mode" field
WhatsAppChannelConfigModeConfig = Annotated[
    Union[
        WhatsAppChannelConfigModeConfig_Voice, WhatsAppChannelConfigModeConfig_Message
    ],
    Field(discriminator="mode"),
]
# TypeAdapter for runtime validation of WhatsAppChannelConfigModeConfig
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

WhatsAppChannelConfigModeConfig_adapter: TypeAdapter[Any] = TypeAdapter(
    WhatsAppChannelConfigModeConfig
)


class WhatsAppChannelConfig(BaseModel):
    """WhatsAppChannelConfig

    :param channel: channel, defaults to None
    :type channel: WhatsAppChannelConfigChannel, optional
    :param whatsapp_phone_number_id: The WhatsApp phone number to call or message from.
    :type whatsapp_phone_number_id: str
    :param mode_config: mode_config
    :type mode_config: WhatsAppChannelConfigModeConfig
    """

    channel: Optional[WhatsAppChannelConfigChannel] = Field(default=None)
    whatsapp_phone_number_id: str = Field(
        description="The WhatsApp phone number to call or message from."
    )
    mode_config: WhatsAppChannelConfigModeConfig
