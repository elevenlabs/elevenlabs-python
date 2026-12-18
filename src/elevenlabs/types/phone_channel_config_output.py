from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .phone_voice_config_output import PhoneVoiceConfigOutput

PhoneChannelConfigOutputChannel = typing.Union[typing.Literal["phone"], typing.Any]


class PhoneChannelConfigOutput(BaseModel):
    """PhoneChannelConfigOutput

    :param channel: channel, defaults to None
    :type channel: PhoneChannelConfigOutputChannel, optional
    :param agent_phone_number_id: The phone number to call from.
    :type agent_phone_number_id: str
    :param mode_config: mode_config, defaults to None
    :type mode_config: PhoneVoiceConfigOutput, optional
    """

    channel: Optional[PhoneChannelConfigOutputChannel] = Field(default=None)
    agent_phone_number_id: str = Field(description="The phone number to call from.")
    mode_config: Optional[PhoneVoiceConfigOutput] = Field(default=None)
