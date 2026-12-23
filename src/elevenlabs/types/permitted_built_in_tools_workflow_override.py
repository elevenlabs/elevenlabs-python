from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .permitted_system_tool_config import PermittedSystemToolConfig


class PermittedBuiltInToolsWorkflowOverride(BaseModel):
    """PermittedBuiltInToolsWorkflowOverride

    :param transfer_to_agent: The transfer to agent tool, defaults to None
    :type transfer_to_agent: PermittedSystemToolConfig, optional
    :param update_state: The update state tool, defaults to None
    :type update_state: PermittedSystemToolConfig, optional
    :param end_call: The end call tool, defaults to None
    :type end_call: PermittedSystemToolConfig, optional
    :param language_detection: The language detection tool, defaults to None
    :type language_detection: PermittedSystemToolConfig, optional
    :param transfer_to_number: The transfer to number tool, defaults to None
    :type transfer_to_number: PermittedSystemToolConfig, optional
    :param skip_turn: The skip turn tool, defaults to None
    :type skip_turn: PermittedSystemToolConfig, optional
    :param play_keypad_touch_tone: The play DTMF tool, defaults to None
    :type play_keypad_touch_tone: PermittedSystemToolConfig, optional
    :param voicemail_detection: The voicemail detection tool ends the call when voicemail is detected. It can leave a spoken message before hanging up, run a saved tool after the call ends, or do both., defaults to None
    :type voicemail_detection: PermittedSystemToolConfig, optional
    """

    transfer_to_agent: Optional[PermittedSystemToolConfig] = Field(
        default=None, description="The transfer to agent tool"
    )
    update_state: Optional[PermittedSystemToolConfig] = Field(
        default=None, description="The update state tool"
    )
    end_call: Optional[PermittedSystemToolConfig] = Field(
        default=None, description="The end call tool"
    )
    language_detection: Optional[PermittedSystemToolConfig] = Field(
        default=None, description="The language detection tool"
    )
    transfer_to_number: Optional[PermittedSystemToolConfig] = Field(
        default=None, description="The transfer to number tool"
    )
    skip_turn: Optional[PermittedSystemToolConfig] = Field(
        default=None, description="The skip turn tool"
    )
    play_keypad_touch_tone: Optional[PermittedSystemToolConfig] = Field(
        default=None, description="The play DTMF tool"
    )
    voicemail_detection: Optional[PermittedSystemToolConfig] = Field(
        default=None,
        description="The voicemail detection tool ends the call when voicemail is detected. It can leave a spoken message before hanging up, run a saved tool after the call ends, or do both.",
    )
