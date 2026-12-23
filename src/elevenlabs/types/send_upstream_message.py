from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .init_ack import InitAck
from .agent_response import AgentResponse
from .pong import Pong

# Union type for SendUpstreamMessage
# Pydantic will attempt to validate against each type in order
SendUpstreamMessage = Union[InitAck, AgentResponse, Pong]
# TypeAdapter for runtime validation of SendUpstreamMessage
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

SendUpstreamMessage_adapter: TypeAdapter[Any] = TypeAdapter(SendUpstreamMessage)
