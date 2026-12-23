from __future__ import annotations
import typing
from typing import Union
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .utils.base_model import BaseModel
from .permitted_conversational_config_api_model_workflow_override import (
    PermittedConversationalConfigApiModelWorkflowOverride,
)
from .withheld import Withheld
from .permitted_position import PermittedPosition
from .knowledge_base_locator import KnowledgeBaseLocator
from .entry_behavior import EntryBehavior

PermittedWorkflowOverrideAgentNodeModelType = typing.Union[
    typing.Literal["override_agent"], typing.Any
]

# Union type for PermittedWorkflowOverrideAgentNodeModelLabel
# Pydantic will attempt to validate against each type in order
PermittedWorkflowOverrideAgentNodeModelLabel = Union[str, Withheld]
# TypeAdapter for runtime validation of PermittedWorkflowOverrideAgentNodeModelLabel
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowOverrideAgentNodeModelLabel_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedWorkflowOverrideAgentNodeModelLabel
)


# Union type for PermittedWorkflowOverrideAgentNodeModelPosition
# Pydantic will attempt to validate against each type in order
PermittedWorkflowOverrideAgentNodeModelPosition = Union[PermittedPosition, Withheld]
# TypeAdapter for runtime validation of PermittedWorkflowOverrideAgentNodeModelPosition
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowOverrideAgentNodeModelPosition_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedWorkflowOverrideAgentNodeModelPosition
)


# Union type for PermittedWorkflowOverrideAgentNodeModelEdgeOrder
# Pydantic will attempt to validate against each type in order
PermittedWorkflowOverrideAgentNodeModelEdgeOrder = Union[List[str], Withheld]
# TypeAdapter for runtime validation of PermittedWorkflowOverrideAgentNodeModelEdgeOrder
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowOverrideAgentNodeModelEdgeOrder_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedWorkflowOverrideAgentNodeModelEdgeOrder)
)


# Union type for PermittedWorkflowOverrideAgentNodeModelAdditionalPrompt
# Pydantic will attempt to validate against each type in order
PermittedWorkflowOverrideAgentNodeModelAdditionalPrompt = Union[str, Withheld]
# TypeAdapter for runtime validation of PermittedWorkflowOverrideAgentNodeModelAdditionalPrompt
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowOverrideAgentNodeModelAdditionalPrompt_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedWorkflowOverrideAgentNodeModelAdditionalPrompt)
)


# Union type for PermittedWorkflowOverrideAgentNodeModelAdditionalKnowledgeBase
# Pydantic will attempt to validate against each type in order
PermittedWorkflowOverrideAgentNodeModelAdditionalKnowledgeBase = Union[
    List[KnowledgeBaseLocator], Withheld
]
# TypeAdapter for runtime validation of PermittedWorkflowOverrideAgentNodeModelAdditionalKnowledgeBase
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowOverrideAgentNodeModelAdditionalKnowledgeBase_adapter: TypeAdapter[
    Any
] = TypeAdapter(PermittedWorkflowOverrideAgentNodeModelAdditionalKnowledgeBase)


# Union type for PermittedWorkflowOverrideAgentNodeModelAdditionalToolIds
# Pydantic will attempt to validate against each type in order
PermittedWorkflowOverrideAgentNodeModelAdditionalToolIds = Union[List[str], Withheld]
# TypeAdapter for runtime validation of PermittedWorkflowOverrideAgentNodeModelAdditionalToolIds
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowOverrideAgentNodeModelAdditionalToolIds_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedWorkflowOverrideAgentNodeModelAdditionalToolIds)
)


# Union type for PermittedWorkflowOverrideAgentNodeModelEntryBehavior
# Pydantic will attempt to validate against each type in order
PermittedWorkflowOverrideAgentNodeModelEntryBehavior = Union[str, Withheld]
# TypeAdapter for runtime validation of PermittedWorkflowOverrideAgentNodeModelEntryBehavior
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowOverrideAgentNodeModelEntryBehavior_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedWorkflowOverrideAgentNodeModelEntryBehavior)
)


# Union type for PermittedWorkflowOverrideAgentNodeModelAllowInterruptionsOnEntry
# Pydantic will attempt to validate against each type in order
PermittedWorkflowOverrideAgentNodeModelAllowInterruptionsOnEntry = Union[bool, Withheld]
# TypeAdapter for runtime validation of PermittedWorkflowOverrideAgentNodeModelAllowInterruptionsOnEntry
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowOverrideAgentNodeModelAllowInterruptionsOnEntry_adapter: TypeAdapter[
    Any
] = TypeAdapter(PermittedWorkflowOverrideAgentNodeModelAllowInterruptionsOnEntry)


class PermittedWorkflowOverrideAgentNodeModel(BaseModel):
    """PermittedWorkflowOverrideAgentNodeModel

    :param type: type
    :type type: PermittedWorkflowOverrideAgentNodeModelType
    :param label: Human-readable label for the node used throughout the UI.
    :type label: PermittedWorkflowOverrideAgentNodeModelLabel
    :param position: Position of the node in the workflow.
    :type position: PermittedWorkflowOverrideAgentNodeModelPosition
    :param edge_order: The ids of outgoing edges in the order they should be evaluated.
    :type edge_order: PermittedWorkflowOverrideAgentNodeModelEdgeOrder
    :param conversation_config: conversation_config
    :type conversation_config: PermittedConversationalConfigApiModelWorkflowOverride
    :param additional_prompt: Specific goal for this subagent. It will be added to the system prompt and can be used to further refine the agent's behavior in this specific context.
    :type additional_prompt: PermittedWorkflowOverrideAgentNodeModelAdditionalPrompt
    :param additional_knowledge_base: Additional knowledge base documents that the subagent has access to. These will be used in addition to the main agent's documents.
    :type additional_knowledge_base: PermittedWorkflowOverrideAgentNodeModelAdditionalKnowledgeBase
    :param additional_tool_ids: IDs of additional tools that the subagent has access to. These will be used in addition to the main agent's tools.
    :type additional_tool_ids: PermittedWorkflowOverrideAgentNodeModelAdditionalToolIds
    :param entry_behavior: Dictates whether this node should immediately generate a response upon entry or wait for the user input. When set to "auto", the behavior will be decided based on the type of the preceding node: "wait_for_user" after the "say" and "start" nodes and "generate_immediately" otherwise.
    :type entry_behavior: PermittedWorkflowOverrideAgentNodeModelEntryBehavior
    :param allow_interruptions_on_entry: Lets the caller interrupt the response this node gives on entry. Ignored unless entry_behavior is "generate_immediately".
    :type allow_interruptions_on_entry: PermittedWorkflowOverrideAgentNodeModelAllowInterruptionsOnEntry
    """

    type: PermittedWorkflowOverrideAgentNodeModelType = Field(default="override_agent")
    label: Optional[PermittedWorkflowOverrideAgentNodeModelLabel] = Field(
        description="Human-readable label for the node used throughout the UI."
    )
    position: PermittedWorkflowOverrideAgentNodeModelPosition = Field(
        description="Position of the node in the workflow."
    )
    edge_order: PermittedWorkflowOverrideAgentNodeModelEdgeOrder = Field(
        description="The ids of outgoing edges in the order they should be evaluated."
    )
    conversation_config: PermittedConversationalConfigApiModelWorkflowOverride
    additional_prompt: PermittedWorkflowOverrideAgentNodeModelAdditionalPrompt = Field(
        description="Specific goal for this subagent. It will be added to the system prompt and can be used to further refine the agent's behavior in this specific context."
    )
    additional_knowledge_base: PermittedWorkflowOverrideAgentNodeModelAdditionalKnowledgeBase = Field(
        description="Additional knowledge base documents that the subagent has access to. These will be used in addition to the main agent's documents."
    )
    additional_tool_ids: PermittedWorkflowOverrideAgentNodeModelAdditionalToolIds = Field(
        description="IDs of additional tools that the subagent has access to. These will be used in addition to the main agent's tools."
    )
    entry_behavior: PermittedWorkflowOverrideAgentNodeModelEntryBehavior = Field(
        description='Dictates whether this node should immediately generate a response upon entry or wait for the user input. When set to "auto", the behavior will be decided based on the type of the preceding node: "wait_for_user" after the "say" and "start" nodes and "generate_immediately" otherwise.'
    )
    allow_interruptions_on_entry: PermittedWorkflowOverrideAgentNodeModelAllowInterruptionsOnEntry = Field(
        description='Lets the caller interrupt the response this node gives on entry. Ignored unless entry_behavior is "generate_immediately".'
    )
