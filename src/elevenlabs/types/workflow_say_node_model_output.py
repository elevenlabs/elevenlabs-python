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
from .position_output import PositionOutput
from .conversational_config_api_model_workflow_override_output import (
    ConversationalConfigApiModelWorkflowOverrideOutput,
)
from .knowledge_base_locator import KnowledgeBaseLocator
from .say_node_literal_message_output import SayNodeLiteralMessageOutput
from .say_node_prompt_message_output import SayNodePromptMessageOutput

WorkflowSayNodeModelOutputType = typing.Union[typing.Literal["say"], typing.Any]


# fernMode variant type for a shared-component member of WorkflowSayNodeModelOutputMessage
class WorkflowSayNodeModelOutputMessage_Literal(SayNodeLiteralMessageOutput):
    type: Literal["literal"] = Field(default="literal")


# fernMode variant type for a shared-component member of WorkflowSayNodeModelOutputMessage
class WorkflowSayNodeModelOutputMessage_Prompt(SayNodePromptMessageOutput):
    type: Literal["prompt"] = Field(default="prompt")


# Union type for WorkflowSayNodeModelOutputMessage
# Pydantic selects the member by the value of its "type" field
WorkflowSayNodeModelOutputMessage = Annotated[
    Union[
        WorkflowSayNodeModelOutputMessage_Literal,
        WorkflowSayNodeModelOutputMessage_Prompt,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of WorkflowSayNodeModelOutputMessage
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

WorkflowSayNodeModelOutputMessage_adapter: TypeAdapter[Any] = TypeAdapter(
    WorkflowSayNodeModelOutputMessage
)


class WorkflowSayNodeModelOutput(BaseModel):
    """WorkflowSayNodeModelOutput

    :param type: type
    :type type: WorkflowSayNodeModelOutputType
    :param label: Human-readable label for the node used throughout the UI.
    :type label: str
    :param position: position
    :type position: PositionOutput
    :param edge_order: The ids of outgoing edges in the order they should be evaluated.
    :type edge_order: List[str]
    :param conversation_config: conversation_config
    :type conversation_config: ConversationalConfigApiModelWorkflowOverrideOutput
    :param additional_prompt: Accepted for consistency with subagent nodes but not used. Describe the message in `message.prompt`, or replace the system prompt with `conversation_config.agent.prompt.prompt`.
    :type additional_prompt: str
    :param additional_knowledge_base: Knowledge base documents available to the LLM while this node generates its message, in addition to the agent's documents.
    :type additional_knowledge_base: List[KnowledgeBaseLocator]
    :param additional_tool_ids: Accepted for consistency with subagent nodes but not used. A say node cannot call tools.
    :type additional_tool_ids: List[str]
    :param message: Message spoken by this node. Use `literal` for exact text or `prompt` to have the LLM generate the message from a description.
    :type message: WorkflowSayNodeModelOutputMessage
    :param wait_for_speech_completion: When true, the workflow only moves to the next node after the message has been fully spoken.
    :type wait_for_speech_completion: bool
    :param wait_for_user_response: When true, the node speaks its message and then waits for the user to reply before evaluating outgoing edges, so edges can branch on the reply. If the user stays silent, the workflow advances after the turn timeout.
    :type wait_for_user_response: bool
    """

    type: WorkflowSayNodeModelOutputType = Field(default="say")
    label: Optional[str] = Field(
        description="Human-readable label for the node used throughout the UI."
    )
    position: PositionOutput
    edge_order: List[str] = Field(
        description="The ids of outgoing edges in the order they should be evaluated."
    )
    conversation_config: ConversationalConfigApiModelWorkflowOverrideOutput
    additional_prompt: str = Field(
        description="Accepted for consistency with subagent nodes but not used. Describe the message in `message.prompt`, or replace the system prompt with `conversation_config.agent.prompt.prompt`."
    )
    additional_knowledge_base: List[KnowledgeBaseLocator] = Field(
        description="Knowledge base documents available to the LLM while this node generates its message, in addition to the agent's documents."
    )
    additional_tool_ids: List[str] = Field(
        description="Accepted for consistency with subagent nodes but not used. A say node cannot call tools."
    )
    message: WorkflowSayNodeModelOutputMessage = Field(
        description="Message spoken by this node. Use `literal` for exact text or `prompt` to have the LLM generate the message from a description."
    )
    wait_for_speech_completion: bool = Field(
        description="When true, the workflow only moves to the next node after the message has been fully spoken."
    )
    wait_for_user_response: bool = Field(
        description="When true, the node speaks its message and then waits for the user to reply before evaluating outgoing edges, so edges can branch on the reply. If the user stays silent, the workflow advances after the turn timeout."
    )
