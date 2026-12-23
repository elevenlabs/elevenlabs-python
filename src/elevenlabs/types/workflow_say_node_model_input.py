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
from .position_input import PositionInput
from .conversational_config_api_model_workflow_override_input import (
    ConversationalConfigApiModelWorkflowOverrideInput,
)
from .knowledge_base_locator import KnowledgeBaseLocator
from .say_node_literal_message_input import SayNodeLiteralMessageInput
from .say_node_prompt_message_input import SayNodePromptMessageInput

WorkflowSayNodeModelInputType = typing.Union[typing.Literal["say"], typing.Any]


# fernMode variant type for a shared-component member of WorkflowSayNodeModelInputMessage
class WorkflowSayNodeModelInputMessage_Literal(SayNodeLiteralMessageInput):
    type: Literal["literal"] = Field(default="literal")


# fernMode variant type for a shared-component member of WorkflowSayNodeModelInputMessage
class WorkflowSayNodeModelInputMessage_Prompt(SayNodePromptMessageInput):
    type: Literal["prompt"] = Field(default="prompt")


# Union type for WorkflowSayNodeModelInputMessage
# Pydantic selects the member by the value of its "type" field
WorkflowSayNodeModelInputMessage = Annotated[
    Union[
        WorkflowSayNodeModelInputMessage_Literal,
        WorkflowSayNodeModelInputMessage_Prompt,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of WorkflowSayNodeModelInputMessage
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

WorkflowSayNodeModelInputMessage_adapter: TypeAdapter[Any] = TypeAdapter(
    WorkflowSayNodeModelInputMessage
)


class WorkflowSayNodeModelInput(BaseModel):
    """WorkflowSayNodeModelInput

    :param type: type, defaults to None
    :type type: WorkflowSayNodeModelInputType, optional
    :param label: Human-readable label for the node used throughout the UI.
    :type label: str
    :param position: position, defaults to None
    :type position: PositionInput, optional
    :param edge_order: The ids of outgoing edges in the order they should be evaluated., defaults to None
    :type edge_order: List[str], optional
    :param conversation_config: conversation_config, defaults to None
    :type conversation_config: ConversationalConfigApiModelWorkflowOverrideInput, optional
    :param additional_prompt: Accepted for consistency with subagent nodes but not used. Describe the message in `message.prompt`, or replace the system prompt with `conversation_config.agent.prompt.prompt`., defaults to None
    :type additional_prompt: str, optional
    :param additional_knowledge_base: Knowledge base documents available to the LLM while this node generates its message, in addition to the agent's documents., defaults to None
    :type additional_knowledge_base: List[KnowledgeBaseLocator], optional
    :param additional_tool_ids: Accepted for consistency with subagent nodes but not used. A say node cannot call tools., defaults to None
    :type additional_tool_ids: List[str], optional
    :param message: Message spoken by this node. Use `literal` for exact text or `prompt` to have the LLM generate the message from a description.
    :type message: WorkflowSayNodeModelInputMessage
    :param wait_for_speech_completion: When true, the workflow only moves to the next node after the message has been fully spoken., defaults to None
    :type wait_for_speech_completion: bool, optional
    :param wait_for_user_response: When true, the node speaks its message and then waits for the user to reply before evaluating outgoing edges, so edges can branch on the reply. If the user stays silent, the workflow advances after the turn timeout., defaults to None
    :type wait_for_user_response: bool, optional
    """

    type: Optional[WorkflowSayNodeModelInputType] = Field(default=None)
    label: Optional[str] = Field(
        description="Human-readable label for the node used throughout the UI."
    )
    position: Optional[PositionInput] = Field(default=None)
    edge_order: Optional[List[str]] = Field(
        default=None,
        description="The ids of outgoing edges in the order they should be evaluated.",
    )
    conversation_config: Optional[ConversationalConfigApiModelWorkflowOverrideInput] = (
        Field(default=None)
    )
    additional_prompt: Optional[str] = Field(
        default=None,
        description="Accepted for consistency with subagent nodes but not used. Describe the message in `message.prompt`, or replace the system prompt with `conversation_config.agent.prompt.prompt`.",
    )
    additional_knowledge_base: Optional[List[KnowledgeBaseLocator]] = Field(
        default=None,
        description="Knowledge base documents available to the LLM while this node generates its message, in addition to the agent's documents.",
    )
    additional_tool_ids: Optional[List[str]] = Field(
        default=None,
        description="Accepted for consistency with subagent nodes but not used. A say node cannot call tools.",
    )
    message: WorkflowSayNodeModelInputMessage = Field(
        description="Message spoken by this node. Use `literal` for exact text or `prompt` to have the LLM generate the message from a description."
    )
    wait_for_speech_completion: Optional[bool] = Field(
        default=None,
        description="When true, the workflow only moves to the next node after the message has been fully spoken.",
    )
    wait_for_user_response: Optional[bool] = Field(
        default=None,
        description="When true, the node speaks its message and then waits for the user to reply before evaluating outgoing edges, so edges can branch on the reply. If the user stays silent, the workflow advances after the turn timeout.",
    )
