from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .dubbing_input_audio_chunk import DubbingInputAudioChunk
from .dubbing_end_of_stream import DubbingEndOfStream

# Union type for SendDubbingStreamMessage
# Pydantic will attempt to validate against each type in order
SendDubbingStreamMessage = Union[DubbingInputAudioChunk, DubbingEndOfStream]
# TypeAdapter for runtime validation of SendDubbingStreamMessage
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

SendDubbingStreamMessage_adapter: TypeAdapter[Any] = TypeAdapter(
    SendDubbingStreamMessage
)
