from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .audio_chunk_multi import AudioChunkMulti
from .final_audio_for_turn_multi import FinalAudioForTurnMulti
from .final_multi import FinalMulti
from .error import Error

# Union type for ReceiveTextToDialogueWebsocketMessageMulti
# Pydantic will attempt to validate against each type in order
ReceiveTextToDialogueWebsocketMessageMulti = Union[
    AudioChunkMulti, FinalAudioForTurnMulti, FinalMulti, Error
]
# TypeAdapter for runtime validation of ReceiveTextToDialogueWebsocketMessageMulti
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

ReceiveTextToDialogueWebsocketMessageMulti_adapter: TypeAdapter[Any] = TypeAdapter(
    ReceiveTextToDialogueWebsocketMessageMulti
)
