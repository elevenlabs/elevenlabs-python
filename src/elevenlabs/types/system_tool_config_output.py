from __future__ import annotations
import typing
from typing import Union
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Literal
from .utils.base_model import BaseModel
from .tool_interruption_mode import ToolInterruptionMode
from .pre_tool_speech_mode import PreToolSpeechMode
from .dynamic_variable_assignment import DynamicVariableAssignment
from .tool_call_sound_type import ToolCallSoundType
from .tool_call_sound_behavior import ToolCallSoundBehavior
from .tool_error_handling_mode import ToolErrorHandlingMode
from .large_result_handling import LargeResultHandling
from .end_call_tool_config import EndCallToolConfig
from .language_detection_tool_config import LanguageDetectionToolConfig
from .transfer_to_agent_tool_config_output import TransferToAgentToolConfigOutput
from .transfer_to_number_tool_config_output import TransferToNumberToolConfigOutput
from .skip_turn_tool_config import SkipTurnToolConfig
from .play_dtmf_tool_config import PlayDtmfToolConfig
from .voicemail_detection_tool_config import VoicemailDetectionToolConfig
from .update_state_tool_config_output import UpdateStateToolConfigOutput
from .knowledge_base_rag_tool_config import KnowledgeBaseRagToolConfig
from .knowledge_base_tool_config import KnowledgeBaseToolConfig
from .start_procedure_tool_config import StartProcedureToolConfig
from .end_procedure_tool_config import EndProcedureToolConfig

SystemToolConfigOutputType = typing.Union[typing.Literal["system"], typing.Any]


# fernMode variant type for a shared-component member of SystemToolConfigOutputParams
class SystemToolConfigOutputParams_EndCall(EndCallToolConfig):
    system_tool_type: Literal["end_call"] = Field(default="end_call")


# fernMode variant type for a shared-component member of SystemToolConfigOutputParams
class SystemToolConfigOutputParams_LanguageDetection(LanguageDetectionToolConfig):
    system_tool_type: Literal["language_detection"] = Field(
        default="language_detection"
    )


# fernMode variant type for a shared-component member of SystemToolConfigOutputParams
class SystemToolConfigOutputParams_TransferToAgent(TransferToAgentToolConfigOutput):
    system_tool_type: Literal["transfer_to_agent"] = Field(default="transfer_to_agent")


# fernMode variant type for a shared-component member of SystemToolConfigOutputParams
class SystemToolConfigOutputParams_TransferToNumber(TransferToNumberToolConfigOutput):
    system_tool_type: Literal["transfer_to_number"] = Field(
        default="transfer_to_number"
    )


# fernMode variant type for a shared-component member of SystemToolConfigOutputParams
class SystemToolConfigOutputParams_SkipTurn(SkipTurnToolConfig):
    system_tool_type: Literal["skip_turn"] = Field(default="skip_turn")


# fernMode variant type for a shared-component member of SystemToolConfigOutputParams
class SystemToolConfigOutputParams_PlayKeypadTouchTone(PlayDtmfToolConfig):
    system_tool_type: Literal["play_keypad_touch_tone"] = Field(
        default="play_keypad_touch_tone"
    )


# fernMode variant type for a shared-component member of SystemToolConfigOutputParams
class SystemToolConfigOutputParams_VoicemailDetection(VoicemailDetectionToolConfig):
    system_tool_type: Literal["voicemail_detection"] = Field(
        default="voicemail_detection"
    )


# fernMode variant type for a shared-component member of SystemToolConfigOutputParams
class SystemToolConfigOutputParams_UpdateState(UpdateStateToolConfigOutput):
    system_tool_type: Literal["update_state"] = Field(default="update_state")


# fernMode variant type for a shared-component member of SystemToolConfigOutputParams
class SystemToolConfigOutputParams_KnowledgeBaseRag(KnowledgeBaseRagToolConfig):
    system_tool_type: Literal["knowledge_base_rag"] = Field(
        default="knowledge_base_rag"
    )


# fernMode variant type for a shared-component member of SystemToolConfigOutputParams
class SystemToolConfigOutputParams_KnowledgeBase(KnowledgeBaseToolConfig):
    system_tool_type: Literal["knowledge_base"] = Field(default="knowledge_base")


# fernMode variant type for a shared-component member of SystemToolConfigOutputParams
class SystemToolConfigOutputParams_StartProcedure(StartProcedureToolConfig):
    system_tool_type: Literal["start_procedure"] = Field(default="start_procedure")


# fernMode variant type for a shared-component member of SystemToolConfigOutputParams
class SystemToolConfigOutputParams_EndProcedure(EndProcedureToolConfig):
    system_tool_type: Literal["end_procedure"] = Field(default="end_procedure")


# Union type for SystemToolConfigOutputParams
# Pydantic selects the member by the value of its "system_tool_type" field
SystemToolConfigOutputParams = Annotated[
    Union[
        SystemToolConfigOutputParams_EndCall,
        SystemToolConfigOutputParams_LanguageDetection,
        SystemToolConfigOutputParams_TransferToAgent,
        SystemToolConfigOutputParams_TransferToNumber,
        SystemToolConfigOutputParams_SkipTurn,
        SystemToolConfigOutputParams_PlayKeypadTouchTone,
        SystemToolConfigOutputParams_VoicemailDetection,
        SystemToolConfigOutputParams_UpdateState,
        SystemToolConfigOutputParams_KnowledgeBaseRag,
        SystemToolConfigOutputParams_KnowledgeBase,
        SystemToolConfigOutputParams_StartProcedure,
        SystemToolConfigOutputParams_EndProcedure,
    ],
    Field(discriminator="system_tool_type"),
]
# TypeAdapter for runtime validation of SystemToolConfigOutputParams
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

SystemToolConfigOutputParams_adapter: TypeAdapter[Any] = TypeAdapter(
    SystemToolConfigOutputParams
)


class SystemToolConfigOutput(BaseModel):
    """A system tool is a tool that is used to call a system method in the server

    :param type: The type of tool, defaults to None
    :type type: SystemToolConfigOutputType, optional
    :param name: name
    :type name: str
    :param description: Description of when the tool should be used and what it does. Leave empty to use the default description that's optimized for the specific tool type., defaults to None
    :type description: str, optional
    :param response_timeout_secs: The maximum time in seconds to wait for the tool call to complete., defaults to None
    :type response_timeout_secs: int, optional
    :param disable_interruptions: DEPRECATED: use `interruption_mode` instead. If true, the user will not be able to interrupt the agent while this tool is running., defaults to None
    :type disable_interruptions: bool, optional
    :param interruption_mode: interruption_mode, defaults to None
    :type interruption_mode: ToolInterruptionMode, optional
    :param force_pre_tool_speech: DEPRECATED: use `pre_tool_speech` instead. If true, the agent will speak before the tool call., defaults to None
    :type force_pre_tool_speech: bool, optional
    :param pre_tool_speech: pre_tool_speech, defaults to None
    :type pre_tool_speech: PreToolSpeechMode, optional
    :param assignments: Configuration for extracting values from tool responses and assigning them to dynamic variables, defaults to None
    :type assignments: List[DynamicVariableAssignment], optional
    :param tool_call_sound: Predefined tool call sound type to play during tool execution. If not specified, no tool call sound will be played., defaults to None
    :type tool_call_sound: ToolCallSoundType, optional
    :param tool_call_sound_behavior: Determines how the tool call sound should be played., defaults to None
    :type tool_call_sound_behavior: ToolCallSoundBehavior, optional
    :param tool_error_handling_mode: Controls how tool errors are processed before being shared with the agent., defaults to None
    :type tool_error_handling_mode: ToolErrorHandlingMode, optional
    :param large_result_handling: How the agent receives a result too large to keep in the conversation. With enabled true, the agent sees a preview of a large result and reads the parts it needs; webhook and API integration tools then accept responses up to 2 MiB when the conversation has read_tool_result. With enabled false, the agent always gets the whole result, and webhook and API integration responses over 256 KiB fail. When omitted or null, a new tool gets enabled true and an update keeps the stored value. A tool returned with null behaves as enabled false., defaults to None
    :type large_result_handling: LargeResultHandling, optional
    :param params: params
    :type params: SystemToolConfigOutputParams
    """

    type: Optional[SystemToolConfigOutputType] = Field(
        default=None, description="The type of tool"
    )
    name: str
    description: Optional[str] = Field(
        default=None,
        description="Description of when the tool should be used and what it does. Leave empty to use the default description that's optimized for the specific tool type.",
    )
    response_timeout_secs: Optional[int] = Field(
        default=None,
        description="The maximum time in seconds to wait for the tool call to complete.",
    )
    disable_interruptions: Optional[bool] = Field(
        default=None,
        description="DEPRECATED: use `interruption_mode` instead. If true, the user will not be able to interrupt the agent while this tool is running.",
    )
    interruption_mode: Optional[ToolInterruptionMode] = Field(default=None)
    force_pre_tool_speech: Optional[bool] = Field(
        default=None,
        description="DEPRECATED: use `pre_tool_speech` instead. If true, the agent will speak before the tool call.",
    )
    pre_tool_speech: Optional[PreToolSpeechMode] = Field(default=None)
    assignments: Optional[List[DynamicVariableAssignment]] = Field(
        default=None,
        description="Configuration for extracting values from tool responses and assigning them to dynamic variables",
    )
    tool_call_sound: Optional[ToolCallSoundType] = Field(
        default=None,
        description="Predefined tool call sound type to play during tool execution. If not specified, no tool call sound will be played.",
    )
    tool_call_sound_behavior: Optional[ToolCallSoundBehavior] = Field(
        default=None, description="Determines how the tool call sound should be played."
    )
    tool_error_handling_mode: Optional[ToolErrorHandlingMode] = Field(
        default=None,
        description="Controls how tool errors are processed before being shared with the agent.",
    )
    large_result_handling: Optional[LargeResultHandling] = Field(
        default=None,
        description="How the agent receives a result too large to keep in the conversation. With enabled true, the agent sees a preview of a large result and reads the parts it needs; webhook and API integration tools then accept responses up to 2 MiB when the conversation has read_tool_result. With enabled false, the agent always gets the whole result, and webhook and API integration responses over 256 KiB fail. When omitted or null, a new tool gets enabled true and an update keeps the stored value. A tool returned with null behaves as enabled false.",
    )
    params: SystemToolConfigOutputParams
