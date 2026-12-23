from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .subtitling_input_audio_chunk import SubtitlingInputAudioChunk
from .subtitling_end_of_stream import SubtitlingEndOfStream

# Union type for SendSubtitlingStreamMessage
# Pydantic will attempt to validate against each type in order
SendSubtitlingStreamMessage = Union[SubtitlingInputAudioChunk, SubtitlingEndOfStream]
# TypeAdapter for runtime validation of SendSubtitlingStreamMessage
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

SendSubtitlingStreamMessage_adapter: TypeAdapter[Any] = TypeAdapter(
    SendSubtitlingStreamMessage
)
