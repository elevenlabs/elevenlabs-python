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
from .realtime_model import RealtimeModel
from .open_ai_audio_config_output import OpenAiAudioConfigOutput
from .open_ai_function_tool import OpenAiFunctionTool
from .open_aimcp_tool import OpenAimcpTool
from .open_ai_tool_choice_function import OpenAiToolChoiceFunction
from .open_ai_tracing_configuration import OpenAiTracingConfiguration


class OpenAiSessionConfigOutput(BaseModel):
    """OpenAiSessionConfigOutput

    :param type: type, defaults to None
    :type type: OpenAiSessionConfigOutputType, optional
    :param model: model, defaults to None
    :type model: RealtimeModel, optional
    :param instructions: instructions, defaults to None
    :type instructions: str, optional
    :param output_modalities: output_modalities, defaults to None
    :type output_modalities: List[str], optional
    :param audio: audio, defaults to None
    :type audio: OpenAiAudioConfigOutput, optional
    :param tools: tools, defaults to None
    :type tools: List[OpenAiSessionConfigOutputToolsItem], optional
    :param tool_choice: tool_choice, defaults to None
    :type tool_choice: OpenAiSessionConfigOutputToolChoice, optional
    :param temperature: temperature, defaults to None
    :type temperature: float, optional
    :param max_response_output_tokens: max_response_output_tokens, defaults to None
    :type max_response_output_tokens: OpenAiSessionConfigOutputMaxResponseOutputTokens, optional
    :param max_duration_seconds: Maximum wall-clock duration of the session in seconds. The session is closed with code 1000 once it is exceeded., defaults to None
    :type max_duration_seconds: int, optional
    :param tracing: tracing, defaults to None
    :type tracing: OpenAiSessionConfigOutputTracing, optional
    """

    type: Optional[OpenAiSessionConfigOutputType] = Field(default=None)
    model: Optional[RealtimeModel] = Field(default=None)
    instructions: Optional[str] = Field(default=None)
    output_modalities: Optional[List[str]] = Field(default=None)
    audio: Optional[OpenAiAudioConfigOutput] = Field(default=None)
    tools: Optional[List[OpenAiSessionConfigOutputToolsItem]] = Field(default=None)
    tool_choice: Optional[OpenAiSessionConfigOutputToolChoice] = Field(default=None)
    temperature: Optional[float] = Field(default=None)
    max_response_output_tokens: Optional[
        OpenAiSessionConfigOutputMaxResponseOutputTokens
    ] = Field(default=None)
    max_duration_seconds: Optional[int] = Field(
        default=None,
        description="Maximum wall-clock duration of the session in seconds. The session is closed with code 1000 once it is exceeded.",
    )
    tracing: Optional[OpenAiSessionConfigOutputTracing] = Field(default=None)


OpenAiSessionConfigOutputType = typing.Union[typing.Literal["realtime"], typing.Any]


# fernMode variant type for a shared-component member of OpenAiSessionConfigOutputToolsItem
class OpenAiSessionConfigOutputToolsItem_Function(OpenAiFunctionTool):
    type: Literal["function"] = Field(default="function")


# fernMode variant type for a shared-component member of OpenAiSessionConfigOutputToolsItem
class OpenAiSessionConfigOutputToolsItem_Mcp(OpenAimcpTool):
    type: Literal["mcp"] = Field(default="mcp")


# Union type for OpenAiSessionConfigOutputToolsItem
# Pydantic selects the member by the value of its "type" field
OpenAiSessionConfigOutputToolsItem = Annotated[
    Union[
        OpenAiSessionConfigOutputToolsItem_Function,
        OpenAiSessionConfigOutputToolsItem_Mcp,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of OpenAiSessionConfigOutputToolsItem
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

OpenAiSessionConfigOutputToolsItem_adapter: TypeAdapter[Any] = TypeAdapter(
    OpenAiSessionConfigOutputToolsItem
)


# Union type for OpenAiSessionConfigOutputToolChoice
# Pydantic will attempt to validate against each type in order
OpenAiSessionConfigOutputToolChoice = Union[str, OpenAiToolChoiceFunction]
# TypeAdapter for runtime validation of OpenAiSessionConfigOutputToolChoice
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

OpenAiSessionConfigOutputToolChoice_adapter: TypeAdapter[Any] = TypeAdapter(
    OpenAiSessionConfigOutputToolChoice
)


MaxResponseOutputTokens22 = typing.Union[typing.Literal["inf"], typing.Any]


# Union type for OpenAiSessionConfigOutputMaxResponseOutputTokens
# Pydantic will attempt to validate against each type in order
OpenAiSessionConfigOutputMaxResponseOutputTokens = Union[int, str]
# TypeAdapter for runtime validation of OpenAiSessionConfigOutputMaxResponseOutputTokens
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

OpenAiSessionConfigOutputMaxResponseOutputTokens_adapter: TypeAdapter[Any] = (
    TypeAdapter(OpenAiSessionConfigOutputMaxResponseOutputTokens)
)


OpenAiSessionConfigOutputTracingZero = typing.Union[typing.Literal["auto"], typing.Any]


# Union type for OpenAiSessionConfigOutputTracing
# Pydantic will attempt to validate against each type in order
OpenAiSessionConfigOutputTracing = Union[str, OpenAiTracingConfiguration]
# TypeAdapter for runtime validation of OpenAiSessionConfigOutputTracing
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

OpenAiSessionConfigOutputTracing_adapter: TypeAdapter[Any] = TypeAdapter(
    OpenAiSessionConfigOutputTracing
)


# Rebuild model to resolve forward references from submodels
OpenAiSessionConfigOutput.model_rebuild()
