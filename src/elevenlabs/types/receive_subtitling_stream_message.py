from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .subtitling_session_started import SubtitlingSessionStarted
from .subtitling_status import SubtitlingStatus
from .subtitling_partial_transcript import SubtitlingPartialTranscript
from .subtitling_final_transcript import SubtitlingFinalTranscript
from .subtitling_partial_subtitle import SubtitlingPartialSubtitle
from .subtitling_committed_subtitle import SubtitlingCommittedSubtitle
from .subtitling_error import SubtitlingError
from .subtitling_auth_error import SubtitlingAuthError
from .subtitling_rate_limited_error import SubtitlingRateLimitedError
from .subtitling_queue_overflow_error import SubtitlingQueueOverflowError
from .subtitling_input_error import SubtitlingInputError
from .subtitling_transcriber_error import SubtitlingTranscriberError
from .subtitling_translation_error import SubtitlingTranslationError
from .subtitling_quota_exceeded_error import SubtitlingQuotaExceededError
from .subtitling_payment_issue_error import SubtitlingPaymentIssueError
from .subtitling_unaccepted_terms_error import SubtitlingUnacceptedTermsError

# Union type for ReceiveSubtitlingStreamMessage
# Pydantic will attempt to validate against each type in order
ReceiveSubtitlingStreamMessage = Union[
    SubtitlingSessionStarted,
    SubtitlingStatus,
    SubtitlingPartialTranscript,
    SubtitlingFinalTranscript,
    SubtitlingPartialSubtitle,
    SubtitlingCommittedSubtitle,
    SubtitlingError,
    SubtitlingAuthError,
    SubtitlingRateLimitedError,
    SubtitlingQueueOverflowError,
    SubtitlingInputError,
    SubtitlingTranscriberError,
    SubtitlingTranslationError,
    SubtitlingQuotaExceededError,
    SubtitlingPaymentIssueError,
    SubtitlingUnacceptedTermsError,
]
# TypeAdapter for runtime validation of ReceiveSubtitlingStreamMessage
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

ReceiveSubtitlingStreamMessage_adapter: TypeAdapter[Any] = TypeAdapter(
    ReceiveSubtitlingStreamMessage
)
