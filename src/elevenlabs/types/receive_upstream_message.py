from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .init import Init
from .user_transcript import UserTranscript
from .ping import Ping
from .close import Close
from .speech_engine_error import SpeechEngineError

# Union type for ReceiveUpstreamMessage
# Pydantic will attempt to validate against each type in order
ReceiveUpstreamMessage = Union[Init, UserTranscript, Ping, Close, SpeechEngineError]
# TypeAdapter for runtime validation of ReceiveUpstreamMessage
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

ReceiveUpstreamMessage_adapter: TypeAdapter[Any] = TypeAdapter(ReceiveUpstreamMessage)
