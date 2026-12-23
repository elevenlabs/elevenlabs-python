from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .input_audio_chunk import InputAudioChunk
from .update_keyterms import UpdateKeyterms

# Union type for SendAudioChunk
# Pydantic will attempt to validate against each type in order
SendAudioChunk = Union[InputAudioChunk, UpdateKeyterms]
# TypeAdapter for runtime validation of SendAudioChunk
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

SendAudioChunk_adapter: TypeAdapter[Any] = TypeAdapter(SendAudioChunk)
