from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .audio_chunk import AudioChunk
from .final_audio_for_turn import FinalAudioForTurn
from .final import Final
from .error import Error

# Union type for ReceiveTextToDialogueWebsocketMessage
# Pydantic will attempt to validate against each type in order
ReceiveTextToDialogueWebsocketMessage = Union[
    AudioChunk, FinalAudioForTurn, Final, Error
]
# TypeAdapter for runtime validation of ReceiveTextToDialogueWebsocketMessage
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

ReceiveTextToDialogueWebsocketMessage_adapter: TypeAdapter[Any] = TypeAdapter(
    ReceiveTextToDialogueWebsocketMessage
)
