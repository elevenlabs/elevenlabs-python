from __future__ import annotations
from typing import Union
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .utils.base_model import BaseModel
from .withheld import Withheld
from .llm import Llm
from .llm_reasoning_effort import LlmReasoningEffort
from .knowledge_base_locator import KnowledgeBaseLocator

# Union type for PermittedPromptAgentApiModelOverridePrompt
# Pydantic will attempt to validate against each type in order
PermittedPromptAgentApiModelOverridePrompt = Union[str, Withheld]
# TypeAdapter for runtime validation of PermittedPromptAgentApiModelOverridePrompt
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedPromptAgentApiModelOverridePrompt_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedPromptAgentApiModelOverridePrompt
)


# Union type for PermittedPromptAgentApiModelOverrideLlm
# Pydantic will attempt to validate against each type in order
PermittedPromptAgentApiModelOverrideLlm = Union[str, Withheld]
# TypeAdapter for runtime validation of PermittedPromptAgentApiModelOverrideLlm
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedPromptAgentApiModelOverrideLlm_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedPromptAgentApiModelOverrideLlm
)


# Union type for PermittedPromptAgentApiModelOverrideReasoningEffort
# Pydantic will attempt to validate against each type in order
PermittedPromptAgentApiModelOverrideReasoningEffort = Union[str, Withheld]
# TypeAdapter for runtime validation of PermittedPromptAgentApiModelOverrideReasoningEffort
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedPromptAgentApiModelOverrideReasoningEffort_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedPromptAgentApiModelOverrideReasoningEffort)
)


# Union type for PermittedPromptAgentApiModelOverrideToolIds
# Pydantic will attempt to validate against each type in order
PermittedPromptAgentApiModelOverrideToolIds = Union[List[str], Withheld]
# TypeAdapter for runtime validation of PermittedPromptAgentApiModelOverrideToolIds
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedPromptAgentApiModelOverrideToolIds_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedPromptAgentApiModelOverrideToolIds
)


# Union type for PermittedPromptAgentApiModelOverrideToolIdsStrict
# Pydantic will attempt to validate against each type in order
PermittedPromptAgentApiModelOverrideToolIdsStrict = Union[bool, Withheld]
# TypeAdapter for runtime validation of PermittedPromptAgentApiModelOverrideToolIdsStrict
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedPromptAgentApiModelOverrideToolIdsStrict_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedPromptAgentApiModelOverrideToolIdsStrict)
)


# Union type for PermittedPromptAgentApiModelOverrideNativeMcpServerIds
# Pydantic will attempt to validate against each type in order
PermittedPromptAgentApiModelOverrideNativeMcpServerIds = Union[List[str], Withheld]
# TypeAdapter for runtime validation of PermittedPromptAgentApiModelOverrideNativeMcpServerIds
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedPromptAgentApiModelOverrideNativeMcpServerIds_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedPromptAgentApiModelOverrideNativeMcpServerIds)
)


# Union type for PermittedPromptAgentApiModelOverrideKnowledgeBase
# Pydantic will attempt to validate against each type in order
PermittedPromptAgentApiModelOverrideKnowledgeBase = Union[
    List[KnowledgeBaseLocator], Withheld
]
# TypeAdapter for runtime validation of PermittedPromptAgentApiModelOverrideKnowledgeBase
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedPromptAgentApiModelOverrideKnowledgeBase_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedPromptAgentApiModelOverrideKnowledgeBase)
)


class PermittedPromptAgentApiModelOverride(BaseModel):
    """PermittedPromptAgentApiModelOverride

    :param prompt: The prompt for the agent, defaults to None
    :type prompt: PermittedPromptAgentApiModelOverridePrompt, optional
    :param llm: The LLM to query with the prompt and the chat history. If using data residency, the LLM must be supported in the data residency environment, defaults to None
    :type llm: PermittedPromptAgentApiModelOverrideLlm, optional
    :param reasoning_effort: Reasoning effort of the model. Only available for some models., defaults to None
    :type reasoning_effort: PermittedPromptAgentApiModelOverrideReasoningEffort, optional
    :param tool_ids: A list of IDs of tools used by the agent, defaults to None
    :type tool_ids: PermittedPromptAgentApiModelOverrideToolIds, optional
    :param tool_ids_strict: Only applies as a conversation override, allowed whenever tool_ids may be overridden. When true, the overridden tool_ids is the full list of tools allowed in the conversation, including tools on workflow nodes. Ignored when set on the agent., defaults to None
    :type tool_ids_strict: PermittedPromptAgentApiModelOverrideToolIdsStrict, optional
    :param native_mcp_server_ids: A list of Native MCP server ids to be used by the agent, defaults to None
    :type native_mcp_server_ids: PermittedPromptAgentApiModelOverrideNativeMcpServerIds, optional
    :param knowledge_base: A list of knowledge bases to be used by the agent, defaults to None
    :type knowledge_base: PermittedPromptAgentApiModelOverrideKnowledgeBase, optional
    """

    prompt: Optional[PermittedPromptAgentApiModelOverridePrompt] = Field(
        default=None, description="The prompt for the agent"
    )
    llm: Optional[PermittedPromptAgentApiModelOverrideLlm] = Field(
        default=None,
        description="The LLM to query with the prompt and the chat history. If using data residency, the LLM must be supported in the data residency environment",
    )
    reasoning_effort: Optional[PermittedPromptAgentApiModelOverrideReasoningEffort] = (
        Field(
            default=None,
            description="Reasoning effort of the model. Only available for some models.",
        )
    )
    tool_ids: Optional[PermittedPromptAgentApiModelOverrideToolIds] = Field(
        default=None, description="A list of IDs of tools used by the agent"
    )
    tool_ids_strict: Optional[PermittedPromptAgentApiModelOverrideToolIdsStrict] = (
        Field(
            default=None,
            description="Only applies as a conversation override, allowed whenever tool_ids may be overridden. When true, the overridden tool_ids is the full list of tools allowed in the conversation, including tools on workflow nodes. Ignored when set on the agent.",
        )
    )
    native_mcp_server_ids: Optional[
        PermittedPromptAgentApiModelOverrideNativeMcpServerIds
    ] = Field(
        default=None,
        description="A list of Native MCP server ids to be used by the agent",
    )
    knowledge_base: Optional[PermittedPromptAgentApiModelOverrideKnowledgeBase] = Field(
        default=None, description="A list of knowledge bases to be used by the agent"
    )
