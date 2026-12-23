from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .dubbing_session_started import DubbingSessionStarted
from .dubbing_status import DubbingStatus
from .dubbing_partial_transcript import DubbingPartialTranscript
from .dubbing_committed_transcript import DubbingCommittedTranscript
from .dubbing_translation import DubbingTranslation
from .dubbing_audio import DubbingAudio
from .dubbing_error_payload import DubbingErrorPayload
from .dubbing_auth_error import DubbingAuthError
from .dubbing_rate_limited_error import DubbingRateLimitedError
from .dubbing_queue_overflow_error import DubbingQueueOverflowError
from .dubbing_invalid_request_error import DubbingInvalidRequestError
from .dubbing_input_error import DubbingInputError
from .dubbing_transcriber_error import DubbingTranscriberError
from .dubbing_translation_error import DubbingTranslationError
from .dubbing_audio_output_error import DubbingAudioOutputError

# Union type for ReceiveDubbingStreamMessage
# Pydantic will attempt to validate against each type in order
ReceiveDubbingStreamMessage = Union[
    DubbingSessionStarted,
    DubbingStatus,
    DubbingPartialTranscript,
    DubbingCommittedTranscript,
    DubbingTranslation,
    DubbingAudio,
    DubbingErrorPayload,
    DubbingAuthError,
    DubbingRateLimitedError,
    DubbingQueueOverflowError,
    DubbingInvalidRequestError,
    DubbingInputError,
    DubbingTranscriberError,
    DubbingTranslationError,
    DubbingAudioOutputError,
]
# TypeAdapter for runtime validation of ReceiveDubbingStreamMessage
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

ReceiveDubbingStreamMessage_adapter: TypeAdapter[Any] = TypeAdapter(
    ReceiveDubbingStreamMessage
)
