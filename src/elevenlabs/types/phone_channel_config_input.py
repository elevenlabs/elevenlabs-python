from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .phone_voice_config_input import PhoneVoiceConfigInput

PhoneChannelConfigInputChannel = typing.Union[typing.Literal["phone"], typing.Any]


class PhoneChannelConfigInput(BaseModel):
    """PhoneChannelConfigInput

    :param channel: channel, defaults to None
    :type channel: PhoneChannelConfigInputChannel, optional
    :param agent_phone_number_id: The phone number to call from.
    :type agent_phone_number_id: str
    :param mode_config: mode_config, defaults to None
    :type mode_config: PhoneVoiceConfigInput, optional
    """

    channel: Optional[PhoneChannelConfigInputChannel] = Field(default=None)
    agent_phone_number_id: str = Field(description="The phone number to call from.")
    mode_config: Optional[PhoneVoiceConfigInput] = Field(default=None)
