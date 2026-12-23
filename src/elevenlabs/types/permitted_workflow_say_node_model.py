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
from .permitted_conversational_config_api_model_workflow_override import (
    PermittedConversationalConfigApiModelWorkflowOverride,
)
from .withheld import Withheld
from .permitted_position import PermittedPosition
from .knowledge_base_locator import KnowledgeBaseLocator
from .say_node_literal_message_output import SayNodeLiteralMessageOutput
from .say_node_prompt_message_output import SayNodePromptMessageOutput

PermittedWorkflowSayNodeModelType = typing.Union[typing.Literal["say"], typing.Any]

# Union type for PermittedWorkflowSayNodeModelLabel
# Pydantic will attempt to validate against each type in order
PermittedWorkflowSayNodeModelLabel = Union[str, Withheld]
# TypeAdapter for runtime validation of PermittedWorkflowSayNodeModelLabel
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowSayNodeModelLabel_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedWorkflowSayNodeModelLabel
)


# Union type for PermittedWorkflowSayNodeModelPosition
# Pydantic will attempt to validate against each type in order
PermittedWorkflowSayNodeModelPosition = Union[PermittedPosition, Withheld]
# TypeAdapter for runtime validation of PermittedWorkflowSayNodeModelPosition
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowSayNodeModelPosition_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedWorkflowSayNodeModelPosition
)


# Union type for PermittedWorkflowSayNodeModelEdgeOrder
# Pydantic will attempt to validate against each type in order
PermittedWorkflowSayNodeModelEdgeOrder = Union[List[str], Withheld]
# TypeAdapter for runtime validation of PermittedWorkflowSayNodeModelEdgeOrder
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowSayNodeModelEdgeOrder_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedWorkflowSayNodeModelEdgeOrder
)


# Union type for PermittedWorkflowSayNodeModelAdditionalPrompt
# Pydantic will attempt to validate against each type in order
PermittedWorkflowSayNodeModelAdditionalPrompt = Union[str, Withheld]
# TypeAdapter for runtime validation of PermittedWorkflowSayNodeModelAdditionalPrompt
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowSayNodeModelAdditionalPrompt_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedWorkflowSayNodeModelAdditionalPrompt
)


# Union type for PermittedWorkflowSayNodeModelAdditionalKnowledgeBase
# Pydantic will attempt to validate against each type in order
PermittedWorkflowSayNodeModelAdditionalKnowledgeBase = Union[
    List[KnowledgeBaseLocator], Withheld
]
# TypeAdapter for runtime validation of PermittedWorkflowSayNodeModelAdditionalKnowledgeBase
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowSayNodeModelAdditionalKnowledgeBase_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedWorkflowSayNodeModelAdditionalKnowledgeBase)
)


# Union type for PermittedWorkflowSayNodeModelAdditionalToolIds
# Pydantic will attempt to validate against each type in order
PermittedWorkflowSayNodeModelAdditionalToolIds = Union[List[str], Withheld]
# TypeAdapter for runtime validation of PermittedWorkflowSayNodeModelAdditionalToolIds
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowSayNodeModelAdditionalToolIds_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedWorkflowSayNodeModelAdditionalToolIds
)


# fernMode variant type for a shared-component member of Message1
class Message1_Literal(SayNodeLiteralMessageOutput):
    type: Literal["literal"] = Field(default="literal")


# fernMode variant type for a shared-component member of Message1
class Message1_Prompt(SayNodePromptMessageOutput):
    type: Literal["prompt"] = Field(default="prompt")


# Union type for Message1
# Pydantic selects the member by the value of its "type" field
Message1 = Annotated[
    Union[Message1_Literal, Message1_Prompt], Field(discriminator="type")
]
# TypeAdapter for runtime validation of Message1
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

Message1_adapter: TypeAdapter[Any] = TypeAdapter(Message1)


# Union type for PermittedWorkflowSayNodeModelMessage
# Pydantic will attempt to validate against each type in order
PermittedWorkflowSayNodeModelMessage = Union[
    SayNodeLiteralMessageOutput, SayNodePromptMessageOutput, Withheld
]
# TypeAdapter for runtime validation of PermittedWorkflowSayNodeModelMessage
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowSayNodeModelMessage_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedWorkflowSayNodeModelMessage
)


# Union type for PermittedWorkflowSayNodeModelWaitForSpeechCompletion
# Pydantic will attempt to validate against each type in order
PermittedWorkflowSayNodeModelWaitForSpeechCompletion = Union[bool, Withheld]
# TypeAdapter for runtime validation of PermittedWorkflowSayNodeModelWaitForSpeechCompletion
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowSayNodeModelWaitForSpeechCompletion_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedWorkflowSayNodeModelWaitForSpeechCompletion)
)


# Union type for PermittedWorkflowSayNodeModelWaitForUserResponse
# Pydantic will attempt to validate against each type in order
PermittedWorkflowSayNodeModelWaitForUserResponse = Union[bool, Withheld]
# TypeAdapter for runtime validation of PermittedWorkflowSayNodeModelWaitForUserResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowSayNodeModelWaitForUserResponse_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedWorkflowSayNodeModelWaitForUserResponse)
)


class PermittedWorkflowSayNodeModel(BaseModel):
    """PermittedWorkflowSayNodeModel

    :param type: type
    :type type: PermittedWorkflowSayNodeModelType
    :param label: Human-readable label for the node used throughout the UI.
    :type label: PermittedWorkflowSayNodeModelLabel
    :param position: Position of the node in the workflow.
    :type position: PermittedWorkflowSayNodeModelPosition
    :param edge_order: The ids of outgoing edges in the order they should be evaluated.
    :type edge_order: PermittedWorkflowSayNodeModelEdgeOrder
    :param conversation_config: conversation_config
    :type conversation_config: PermittedConversationalConfigApiModelWorkflowOverride
    :param additional_prompt: Specific goal for this subagent. It will be added to the system prompt and can be used to further refine the agent's behavior in this specific context.
    :type additional_prompt: PermittedWorkflowSayNodeModelAdditionalPrompt
    :param additional_knowledge_base: Additional knowledge base documents that the subagent has access to. These will be used in addition to the main agent's documents.
    :type additional_knowledge_base: PermittedWorkflowSayNodeModelAdditionalKnowledgeBase
    :param additional_tool_ids: IDs of additional tools that the subagent has access to. These will be used in addition to the main agent's tools.
    :type additional_tool_ids: PermittedWorkflowSayNodeModelAdditionalToolIds
    :param message: Message to be said by this node.
    :type message: PermittedWorkflowSayNodeModelMessage
    :param wait_for_speech_completion: When enabled, the say node will wait for the speech output to be fully delivered before progressing to the next node in the workflow.
    :type wait_for_speech_completion: PermittedWorkflowSayNodeModelWaitForSpeechCompletion
    :param wait_for_user_response: When enabled, the say node speaks its message and then waits for the user to respond before evaluating outgoing edges and progressing. On silence, advances after the conversation turn timeout.
    :type wait_for_user_response: PermittedWorkflowSayNodeModelWaitForUserResponse
    """

    type: PermittedWorkflowSayNodeModelType = Field(default="say")
    label: Optional[PermittedWorkflowSayNodeModelLabel] = Field(
        description="Human-readable label for the node used throughout the UI."
    )
    position: PermittedWorkflowSayNodeModelPosition = Field(
        description="Position of the node in the workflow."
    )
    edge_order: PermittedWorkflowSayNodeModelEdgeOrder = Field(
        description="The ids of outgoing edges in the order they should be evaluated."
    )
    conversation_config: PermittedConversationalConfigApiModelWorkflowOverride
    additional_prompt: PermittedWorkflowSayNodeModelAdditionalPrompt = Field(
        description="Specific goal for this subagent. It will be added to the system prompt and can be used to further refine the agent's behavior in this specific context."
    )
    additional_knowledge_base: PermittedWorkflowSayNodeModelAdditionalKnowledgeBase = Field(
        description="Additional knowledge base documents that the subagent has access to. These will be used in addition to the main agent's documents."
    )
    additional_tool_ids: PermittedWorkflowSayNodeModelAdditionalToolIds = Field(
        description="IDs of additional tools that the subagent has access to. These will be used in addition to the main agent's tools."
    )
    message: PermittedWorkflowSayNodeModelMessage = Field(
        description="Message to be said by this node."
    )
    wait_for_speech_completion: PermittedWorkflowSayNodeModelWaitForSpeechCompletion = Field(
        description="When enabled, the say node will wait for the speech output to be fully delivered before progressing to the next node in the workflow."
    )
    wait_for_user_response: PermittedWorkflowSayNodeModelWaitForUserResponse = Field(
        description="When enabled, the say node speaks its message and then waits for the user to respond before evaluating outgoing edges and progressing. On silence, advances after the conversation turn timeout."
    )
