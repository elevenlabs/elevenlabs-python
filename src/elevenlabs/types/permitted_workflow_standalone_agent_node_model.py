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
from .withheld import Withheld
from .permitted_position import PermittedPosition

PermittedWorkflowStandaloneAgentNodeModelType = typing.Union[
    typing.Literal["standalone_agent"], typing.Any
]

# Union type for PermittedWorkflowStandaloneAgentNodeModelLabel
# Pydantic will attempt to validate against each type in order
PermittedWorkflowStandaloneAgentNodeModelLabel = Union[str, Withheld]
# TypeAdapter for runtime validation of PermittedWorkflowStandaloneAgentNodeModelLabel
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowStandaloneAgentNodeModelLabel_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedWorkflowStandaloneAgentNodeModelLabel
)


# Union type for PermittedWorkflowStandaloneAgentNodeModelPosition
# Pydantic will attempt to validate against each type in order
PermittedWorkflowStandaloneAgentNodeModelPosition = Union[PermittedPosition, Withheld]
# TypeAdapter for runtime validation of PermittedWorkflowStandaloneAgentNodeModelPosition
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowStandaloneAgentNodeModelPosition_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedWorkflowStandaloneAgentNodeModelPosition)
)


# Union type for PermittedWorkflowStandaloneAgentNodeModelEdgeOrder
# Pydantic will attempt to validate against each type in order
PermittedWorkflowStandaloneAgentNodeModelEdgeOrder = Union[List[str], Withheld]
# TypeAdapter for runtime validation of PermittedWorkflowStandaloneAgentNodeModelEdgeOrder
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowStandaloneAgentNodeModelEdgeOrder_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedWorkflowStandaloneAgentNodeModelEdgeOrder)
)


# Union type for PermittedWorkflowStandaloneAgentNodeModelAgentId
# Pydantic will attempt to validate against each type in order
PermittedWorkflowStandaloneAgentNodeModelAgentId = Union[str, Withheld]
# TypeAdapter for runtime validation of PermittedWorkflowStandaloneAgentNodeModelAgentId
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowStandaloneAgentNodeModelAgentId_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedWorkflowStandaloneAgentNodeModelAgentId)
)


# Union type for PermittedWorkflowStandaloneAgentNodeModelBranchId
# Pydantic will attempt to validate against each type in order
PermittedWorkflowStandaloneAgentNodeModelBranchId = Union[str, Withheld]
# TypeAdapter for runtime validation of PermittedWorkflowStandaloneAgentNodeModelBranchId
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowStandaloneAgentNodeModelBranchId_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedWorkflowStandaloneAgentNodeModelBranchId)
)


# Union type for PermittedWorkflowStandaloneAgentNodeModelNodeId
# Pydantic will attempt to validate against each type in order
PermittedWorkflowStandaloneAgentNodeModelNodeId = Union[str, Withheld]
# TypeAdapter for runtime validation of PermittedWorkflowStandaloneAgentNodeModelNodeId
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowStandaloneAgentNodeModelNodeId_adapter: TypeAdapter[Any] = TypeAdapter(
    PermittedWorkflowStandaloneAgentNodeModelNodeId
)


# Union type for PermittedWorkflowStandaloneAgentNodeModelDelayMs
# Pydantic will attempt to validate against each type in order
PermittedWorkflowStandaloneAgentNodeModelDelayMs = Union[int, Withheld]
# TypeAdapter for runtime validation of PermittedWorkflowStandaloneAgentNodeModelDelayMs
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowStandaloneAgentNodeModelDelayMs_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedWorkflowStandaloneAgentNodeModelDelayMs)
)


# Union type for PermittedWorkflowStandaloneAgentNodeModelTransferMessage
# Pydantic will attempt to validate against each type in order
PermittedWorkflowStandaloneAgentNodeModelTransferMessage = Union[str, Withheld]
# TypeAdapter for runtime validation of PermittedWorkflowStandaloneAgentNodeModelTransferMessage
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowStandaloneAgentNodeModelTransferMessage_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedWorkflowStandaloneAgentNodeModelTransferMessage)
)


# Union type for PermittedWorkflowStandaloneAgentNodeModelEnableTransferredAgentFirstMessage
# Pydantic will attempt to validate against each type in order
PermittedWorkflowStandaloneAgentNodeModelEnableTransferredAgentFirstMessage = Union[
    bool, Withheld
]
# TypeAdapter for runtime validation of PermittedWorkflowStandaloneAgentNodeModelEnableTransferredAgentFirstMessage
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowStandaloneAgentNodeModelEnableTransferredAgentFirstMessage_adapter: TypeAdapter[
    Any
] = TypeAdapter(
    PermittedWorkflowStandaloneAgentNodeModelEnableTransferredAgentFirstMessage
)


# Union type for PermittedWorkflowStandaloneAgentNodeModelPreserveClientTtsOverrides
# Pydantic will attempt to validate against each type in order
PermittedWorkflowStandaloneAgentNodeModelPreserveClientTtsOverrides = Union[
    bool, Withheld
]
# TypeAdapter for runtime validation of PermittedWorkflowStandaloneAgentNodeModelPreserveClientTtsOverrides
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowStandaloneAgentNodeModelPreserveClientTtsOverrides_adapter: TypeAdapter[
    Any
] = TypeAdapter(PermittedWorkflowStandaloneAgentNodeModelPreserveClientTtsOverrides)


# Union type for PermittedWorkflowStandaloneAgentNodeModelPreserveVoiceSettings
# Pydantic will attempt to validate against each type in order
PermittedWorkflowStandaloneAgentNodeModelPreserveVoiceSettings = Union[bool, Withheld]
# TypeAdapter for runtime validation of PermittedWorkflowStandaloneAgentNodeModelPreserveVoiceSettings
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedWorkflowStandaloneAgentNodeModelPreserveVoiceSettings_adapter: TypeAdapter[
    Any
] = TypeAdapter(PermittedWorkflowStandaloneAgentNodeModelPreserveVoiceSettings)


class PermittedWorkflowStandaloneAgentNodeModel(BaseModel):
    """PermittedWorkflowStandaloneAgentNodeModel

    :param type: type
    :type type: PermittedWorkflowStandaloneAgentNodeModelType
    :param label: Human-readable label for the node used throughout the UI.
    :type label: PermittedWorkflowStandaloneAgentNodeModelLabel
    :param position: Position of the node in the workflow.
    :type position: PermittedWorkflowStandaloneAgentNodeModelPosition
    :param edge_order: The ids of outgoing edges in the order they should be evaluated.
    :type edge_order: PermittedWorkflowStandaloneAgentNodeModelEdgeOrder
    :param agent_id: The ID of the agent to transfer the conversation to. None means transfer within the current agent.
    :type agent_id: PermittedWorkflowStandaloneAgentNodeModelAgentId
    :param branch_id: Optional branch ID for the target agent. None follows the target agent's traffic deployment, or uses its main branch when node_id is set.
    :type branch_id: PermittedWorkflowStandaloneAgentNodeModelBranchId
    :param node_id: Optional target node ID in the destination agent's workflow. When set, the transfer starts at this node instead of the default entry node.
    :type node_id: PermittedWorkflowStandaloneAgentNodeModelNodeId
    :param delay_ms: Artificial delay in milliseconds applied before transferring the conversation.
    :type delay_ms: PermittedWorkflowStandaloneAgentNodeModelDelayMs
    :param transfer_message: Optional message sent to the user before the transfer is initiated.
    :type transfer_message: PermittedWorkflowStandaloneAgentNodeModelTransferMessage
    :param enable_transferred_agent_first_message: Whether to enable the transferred agent to send its configured first message after the transfer.
    :type enable_transferred_agent_first_message: PermittedWorkflowStandaloneAgentNodeModelEnableTransferredAgentFirstMessage
    :param preserve_client_tts_overrides: Defines whether TTS client overrides should be carried over to the transferred agent.
    :type preserve_client_tts_overrides: PermittedWorkflowStandaloneAgentNodeModelPreserveClientTtsOverrides
    :param preserve_voice_settings: Defines whether the base voice, TTS model and voice settings should be carried over to the transferred agent.
    :type preserve_voice_settings: PermittedWorkflowStandaloneAgentNodeModelPreserveVoiceSettings
    """

    type: PermittedWorkflowStandaloneAgentNodeModelType = Field(
        default="standalone_agent"
    )
    label: Optional[PermittedWorkflowStandaloneAgentNodeModelLabel] = Field(
        description="Human-readable label for the node used throughout the UI."
    )
    position: PermittedWorkflowStandaloneAgentNodeModelPosition = Field(
        description="Position of the node in the workflow."
    )
    edge_order: PermittedWorkflowStandaloneAgentNodeModelEdgeOrder = Field(
        description="The ids of outgoing edges in the order they should be evaluated."
    )
    agent_id: Optional[PermittedWorkflowStandaloneAgentNodeModelAgentId] = Field(
        description="The ID of the agent to transfer the conversation to. None means transfer within the current agent."
    )
    branch_id: Optional[PermittedWorkflowStandaloneAgentNodeModelBranchId] = Field(
        description="Optional branch ID for the target agent. None follows the target agent's traffic deployment, or uses its main branch when node_id is set."
    )
    node_id: Optional[PermittedWorkflowStandaloneAgentNodeModelNodeId] = Field(
        description="Optional target node ID in the destination agent's workflow. When set, the transfer starts at this node instead of the default entry node."
    )
    delay_ms: PermittedWorkflowStandaloneAgentNodeModelDelayMs = Field(
        description="Artificial delay in milliseconds applied before transferring the conversation."
    )
    transfer_message: Optional[
        PermittedWorkflowStandaloneAgentNodeModelTransferMessage
    ] = Field(
        description="Optional message sent to the user before the transfer is initiated."
    )
    enable_transferred_agent_first_message: PermittedWorkflowStandaloneAgentNodeModelEnableTransferredAgentFirstMessage = Field(
        description="Whether to enable the transferred agent to send its configured first message after the transfer."
    )
    preserve_client_tts_overrides: PermittedWorkflowStandaloneAgentNodeModelPreserveClientTtsOverrides = Field(
        description="Defines whether TTS client overrides should be carried over to the transferred agent."
    )
    preserve_voice_settings: PermittedWorkflowStandaloneAgentNodeModelPreserveVoiceSettings = Field(
        description="Defines whether the base voice, TTS model and voice settings should be carried over to the transferred agent."
    )
