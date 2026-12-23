from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .speech_to_text_chunk_response_model import SpeechToTextChunkResponseModel
from .multichannel_speech_to_text_response_model import (
    MultichannelSpeechToTextResponseModel,
)

# Union type for GetTranscriptsResponse
# Pydantic will attempt to validate against each type in order
GetTranscriptsResponse = Union[
    SpeechToTextChunkResponseModel, MultichannelSpeechToTextResponseModel
]
# TypeAdapter for runtime validation of GetTranscriptsResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

GetTranscriptsResponse_adapter: TypeAdapter[Any] = TypeAdapter(GetTranscriptsResponse)
