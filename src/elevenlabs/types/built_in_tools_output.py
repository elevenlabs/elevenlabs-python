from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .system_tool_config_output import SystemToolConfigOutput


class BuiltInToolsOutput(BaseModel):
    """System tools a conversational agent can be given. Deliberately not named ConversationalBuiltInTools: BuiltInToolsInput and BuiltInToolsOutput are part of the public API spec and the generated SDKs.

    :param transfer_to_agent: The transfer to agent tool, defaults to None
    :type transfer_to_agent: SystemToolConfigOutput, optional
    :param update_state: The update state tool, defaults to None
    :type update_state: SystemToolConfigOutput, optional
    :param end_call: The end call tool, defaults to None
    :type end_call: SystemToolConfigOutput, optional
    :param language_detection: The language detection tool, defaults to None
    :type language_detection: SystemToolConfigOutput, optional
    :param transfer_to_number: The transfer to number tool, defaults to None
    :type transfer_to_number: SystemToolConfigOutput, optional
    :param skip_turn: The skip turn tool, defaults to None
    :type skip_turn: SystemToolConfigOutput, optional
    :param play_keypad_touch_tone: The play DTMF tool, defaults to None
    :type play_keypad_touch_tone: SystemToolConfigOutput, optional
    :param voicemail_detection: The voicemail detection tool ends the call when voicemail is detected. It can leave a spoken message before hanging up, run a saved tool after the call ends, or do both., defaults to None
    :type voicemail_detection: SystemToolConfigOutput, optional
    """

    transfer_to_agent: Optional[SystemToolConfigOutput] = Field(
        default=None, description="The transfer to agent tool"
    )
    update_state: Optional[SystemToolConfigOutput] = Field(
        default=None, description="The update state tool"
    )
    end_call: Optional[SystemToolConfigOutput] = Field(
        default=None, description="The end call tool"
    )
    language_detection: Optional[SystemToolConfigOutput] = Field(
        default=None, description="The language detection tool"
    )
    transfer_to_number: Optional[SystemToolConfigOutput] = Field(
        default=None, description="The transfer to number tool"
    )
    skip_turn: Optional[SystemToolConfigOutput] = Field(
        default=None, description="The skip turn tool"
    )
    play_keypad_touch_tone: Optional[SystemToolConfigOutput] = Field(
        default=None, description="The play DTMF tool"
    )
    voicemail_detection: Optional[SystemToolConfigOutput] = Field(
        default=None,
        description="The voicemail detection tool ends the call when voicemail is detected. It can leave a spoken message before hanging up, run a saved tool after the call ends, or do both.",
    )
