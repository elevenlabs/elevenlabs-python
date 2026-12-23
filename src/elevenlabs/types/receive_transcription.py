from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .session_started import SessionStarted
from .session_resumed import SessionResumed
from .session_state_reset import SessionStateReset
from .partial_transcript import PartialTranscript
from .eager_end_of_turn import EagerEndOfTurn
from .turn_resumed import TurnResumed
from .committed_transcript import CommittedTranscript
from .diarized_transcript import DiarizedTranscript
from .speakers_merged import SpeakersMerged
from .speaker_names import SpeakerNames
from .committed_transcript_with_timestamps import CommittedTranscriptWithTimestamps
from .committed_transcript_entities import CommittedTranscriptEntities
from .redacted_transcript import RedactedTranscript
from .edited_transcript import EditedTranscript
from .scribe_warning import ScribeWarning
from .keyterms_updated import KeytermsUpdated
from .keyterms_update_rejected import KeytermsUpdateRejected
from .scribe_error import ScribeError
from .scribe_auth_error import ScribeAuthError
from .scribe_quota_exceeded_error import ScribeQuotaExceededError
from .scribe_throttled_error import ScribeThrottledError
from .scribe_unaccepted_terms_error import ScribeUnacceptedTermsError
from .scribe_rate_limited_error import ScribeRateLimitedError
from .scribe_queue_overflow_error import ScribeQueueOverflowError
from .scribe_resource_exhausted_error import ScribeResourceExhaustedError
from .scribe_session_time_limit_exceeded_error import (
    ScribeSessionTimeLimitExceededError,
)
from .scribe_input_error import ScribeInputError
from .scribe_invalid_request_error import ScribeInvalidRequestError
from .scribe_chunk_size_exceeded_error import ScribeChunkSizeExceededError
from .scribe_insufficient_audio_activity_error import (
    ScribeInsufficientAudioActivityError,
)
from .scribe_transcriber_error import ScribeTranscriberError

# Union type for ReceiveTranscription
# Pydantic will attempt to validate against each type in order
ReceiveTranscription = Union[
    SessionStarted,
    SessionResumed,
    SessionStateReset,
    PartialTranscript,
    EagerEndOfTurn,
    TurnResumed,
    CommittedTranscript,
    DiarizedTranscript,
    SpeakersMerged,
    SpeakerNames,
    CommittedTranscriptWithTimestamps,
    CommittedTranscriptEntities,
    RedactedTranscript,
    EditedTranscript,
    ScribeWarning,
    KeytermsUpdated,
    KeytermsUpdateRejected,
    ScribeError,
    ScribeAuthError,
    ScribeQuotaExceededError,
    ScribeThrottledError,
    ScribeUnacceptedTermsError,
    ScribeRateLimitedError,
    ScribeQueueOverflowError,
    ScribeResourceExhaustedError,
    ScribeSessionTimeLimitExceededError,
    ScribeInputError,
    ScribeInvalidRequestError,
    ScribeChunkSizeExceededError,
    ScribeInsufficientAudioActivityError,
    ScribeTranscriberError,
]
# TypeAdapter for runtime validation of ReceiveTranscription
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

ReceiveTranscription_adapter: TypeAdapter[Any] = TypeAdapter(ReceiveTranscription)
