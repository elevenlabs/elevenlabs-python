from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel

VoicemailDetectionToolConfigSystemToolType = typing.Union[
    typing.Literal["voicemail_detection"], typing.Any
]


class VoicemailDetectionToolConfig(BaseModel):
    """End the call when the agent detects a voicemail greeting instead of a human. The agent can leave a spoken message before hanging up, run a saved tool after the call ends, do both, or do neither.

    :param system_tool_type: system_tool_type, defaults to None
    :type system_tool_type: VoicemailDetectionToolConfigSystemToolType, optional
    :param voicemail_message: Optional message to leave on voicemail when detected. If not provided, the call will end immediately when voicemail is detected. Supports dynamic variables (e.g., {{system__time}}, {{system__call_duration_secs}}, {{custom_variable}})., defaults to None
    :type voicemail_message: str, optional
    :param follow_up_tool_id: ID of an existing workspace webhook, integration webhook, or code tool. Set this on the agent, not a workflow node. When voicemail is detected, the agent collects the tool's inputs and runs it after the call ends, even if no voicemail_message is set. For example, select a tool that sends the recipient a WhatsApp message. Set to null for no follow-up. The tool does not run in simulations or in workspaces that require PCI compliance., defaults to None
    :type follow_up_tool_id: str, optional
    """

    system_tool_type: Optional[VoicemailDetectionToolConfigSystemToolType] = Field(
        default=None
    )
    voicemail_message: Optional[str] = Field(
        default=None,
        description="Optional message to leave on voicemail when detected. If not provided, the call will end immediately when voicemail is detected. Supports dynamic variables (e.g., {{system__time}}, {{system__call_duration_secs}}, {{custom_variable}}).",
    )
    follow_up_tool_id: Optional[str] = Field(
        default=None,
        description="ID of an existing workspace webhook, integration webhook, or code tool. Set this on the agent, not a workflow node. When voicemail is detected, the agent collects the tool's inputs and runs it after the call ends, even if no voicemail_message is set. For example, select a tool that sends the recipient a WhatsApp message. Set to null for no follow-up. The tool does not run in simulations or in workspaces that require PCI compliance.",
    )
