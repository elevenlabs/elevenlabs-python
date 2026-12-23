from __future__ import annotations
import typing
from typing import Union
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Dict
from typing import Literal
from .utils.base_model import BaseModel
from .realtime_model import RealtimeModel
from .open_ai_audio_config_input import OpenAiAudioConfigInput
from .open_ai_function_tool import OpenAiFunctionTool
from .open_aimcp_tool import OpenAimcpTool
from .open_ai_tool_choice_function import OpenAiToolChoiceFunction
from .open_ai_turn_detection import OpenAiTurnDetection
from .open_ai_tracing_configuration import OpenAiTracingConfiguration


class OpenAiSessionConfigInput(BaseModel):
    """OpenAiSessionConfigInput

    :param type: type, defaults to None
    :type type: OpenAiSessionConfigInputType, optional
    :param model: model, defaults to None
    :type model: RealtimeModel, optional
    :param instructions: instructions, defaults to None
    :type instructions: str, optional
    :param output_modalities: output_modalities, defaults to None
    :type output_modalities: List[str], optional
    :param audio: audio, defaults to None
    :type audio: OpenAiAudioConfigInput, optional
    :param tools: tools, defaults to None
    :type tools: List[OpenAiSessionConfigInputToolsItem], optional
    :param tool_choice: tool_choice, defaults to None
    :type tool_choice: OpenAiSessionConfigInputToolChoice, optional
    :param temperature: temperature, defaults to None
    :type temperature: float, optional
    :param max_response_output_tokens: max_response_output_tokens, defaults to None
    :type max_response_output_tokens: OpenAiSessionConfigInputMaxResponseOutputTokens, optional
    :param max_duration_seconds: Maximum wall-clock duration of the session in seconds. The session is closed with code 1000 once it is exceeded., defaults to None
    :type max_duration_seconds: int, optional
    :param turn_detection: turn_detection, defaults to None
    :type turn_detection: OpenAiSessionConfigInputTurnDetection, optional
    :param tracing: tracing, defaults to None
    :type tracing: OpenAiSessionConfigInputTracing, optional
    :param include: include, defaults to None
    :type include: List[str], optional
    :param parallel_tool_calls: parallel_tool_calls, defaults to None
    :type parallel_tool_calls: bool, optional
    :param reasoning: reasoning, defaults to None
    :type reasoning: Dict[str, Any], optional
    :param truncation: truncation, defaults to None
    :type truncation: OpenAiSessionConfigInputTruncation, optional
    :param prompt: prompt, defaults to None
    :type prompt: Dict[str, Any], optional
    """

    type: Optional[OpenAiSessionConfigInputType] = Field(default=None)
    model: Optional[RealtimeModel] = Field(default=None)
    instructions: Optional[str] = Field(default=None)
    output_modalities: Optional[List[str]] = Field(default=None)
    audio: Optional[OpenAiAudioConfigInput] = Field(default=None)
    tools: Optional[List[OpenAiSessionConfigInputToolsItem]] = Field(default=None)
    tool_choice: Optional[OpenAiSessionConfigInputToolChoice] = Field(default=None)
    temperature: Optional[float] = Field(default=None)
    max_response_output_tokens: Optional[
        OpenAiSessionConfigInputMaxResponseOutputTokens
    ] = Field(default=None)
    max_duration_seconds: Optional[int] = Field(
        default=None,
        description="Maximum wall-clock duration of the session in seconds. The session is closed with code 1000 once it is exceeded.",
    )
    turn_detection: Optional[OpenAiSessionConfigInputTurnDetection] = Field(
        default=None
    )
    tracing: Optional[OpenAiSessionConfigInputTracing] = Field(default=None)
    include: Optional[List[str]] = Field(default=None)
    parallel_tool_calls: Optional[bool] = Field(default=None)
    reasoning: Optional[Dict[str, Any]] = Field(default=None)
    truncation: Optional[OpenAiSessionConfigInputTruncation] = Field(default=None)
    prompt: Optional[Dict[str, Any]] = Field(default=None)


OpenAiSessionConfigInputType = typing.Union[typing.Literal["realtime"], typing.Any]


# fernMode variant type for a shared-component member of OpenAiSessionConfigInputToolsItem
class OpenAiSessionConfigInputToolsItem_Function(OpenAiFunctionTool):
    type: Literal["function"] = Field(default="function")


# fernMode variant type for a shared-component member of OpenAiSessionConfigInputToolsItem
class OpenAiSessionConfigInputToolsItem_Mcp(OpenAimcpTool):
    type: Literal["mcp"] = Field(default="mcp")


# Union type for OpenAiSessionConfigInputToolsItem
# Pydantic selects the member by the value of its "type" field
OpenAiSessionConfigInputToolsItem = Annotated[
    Union[
        OpenAiSessionConfigInputToolsItem_Function,
        OpenAiSessionConfigInputToolsItem_Mcp,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of OpenAiSessionConfigInputToolsItem
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

OpenAiSessionConfigInputToolsItem_adapter: TypeAdapter[Any] = TypeAdapter(
    OpenAiSessionConfigInputToolsItem
)


# Union type for OpenAiSessionConfigInputToolChoice
# Pydantic will attempt to validate against each type in order
OpenAiSessionConfigInputToolChoice = Union[str, OpenAiToolChoiceFunction]
# TypeAdapter for runtime validation of OpenAiSessionConfigInputToolChoice
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

OpenAiSessionConfigInputToolChoice_adapter: TypeAdapter[Any] = TypeAdapter(
    OpenAiSessionConfigInputToolChoice
)


MaxResponseOutputTokens21 = typing.Union[typing.Literal["inf"], typing.Any]


# Union type for OpenAiSessionConfigInputMaxResponseOutputTokens
# Pydantic will attempt to validate against each type in order
OpenAiSessionConfigInputMaxResponseOutputTokens = Union[int, str]
# TypeAdapter for runtime validation of OpenAiSessionConfigInputMaxResponseOutputTokens
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

OpenAiSessionConfigInputMaxResponseOutputTokens_adapter: TypeAdapter[Any] = TypeAdapter(
    OpenAiSessionConfigInputMaxResponseOutputTokens
)


# Union type for OpenAiSessionConfigInputTurnDetection
# Pydantic will attempt to validate against each type in order
OpenAiSessionConfigInputTurnDetection = Union[OpenAiTurnDetection, str]
# TypeAdapter for runtime validation of OpenAiSessionConfigInputTurnDetection
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

OpenAiSessionConfigInputTurnDetection_adapter: TypeAdapter[Any] = TypeAdapter(
    OpenAiSessionConfigInputTurnDetection
)


OpenAiSessionConfigInputTracingZero = typing.Union[typing.Literal["auto"], typing.Any]


# Union type for OpenAiSessionConfigInputTracing
# Pydantic will attempt to validate against each type in order
OpenAiSessionConfigInputTracing = Union[str, OpenAiTracingConfiguration]
# TypeAdapter for runtime validation of OpenAiSessionConfigInputTracing
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

OpenAiSessionConfigInputTracing_adapter: TypeAdapter[Any] = TypeAdapter(
    OpenAiSessionConfigInputTracing
)


# Union type for OpenAiSessionConfigInputTruncation
# Pydantic will attempt to validate against each type in order
OpenAiSessionConfigInputTruncation = Union[str, Dict[str, Any]]
# TypeAdapter for runtime validation of OpenAiSessionConfigInputTruncation
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

OpenAiSessionConfigInputTruncation_adapter: TypeAdapter[Any] = TypeAdapter(
    OpenAiSessionConfigInputTruncation
)


# Rebuild model to resolve forward references from submodels
OpenAiSessionConfigInput.model_rebuild()
