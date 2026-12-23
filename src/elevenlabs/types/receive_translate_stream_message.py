from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .translate_session_started import TranslateSessionStarted
from .translate_status import TranslateStatus
from .translate_partial_transcript import TranslatePartialTranscript
from .translate_final_transcript import TranslateFinalTranscript
from .translate_translation import TranslateTranslation
from .translate_audio import TranslateAudio
from .translate_error import TranslateError
from .translate_auth_error import TranslateAuthError
from .translate_rate_limited_error import TranslateRateLimitedError
from .translate_queue_overflow_error import TranslateQueueOverflowError
from .translate_input_error import TranslateInputError
from .translate_transcriber_error import TranslateTranscriberError
from .translate_translation_error import TranslateTranslationError
from .translate_audio_output_error import TranslateAudioOutputError
from .translate_quota_exceeded_error import TranslateQuotaExceededError
from .translate_payment_issue_error import TranslatePaymentIssueError
from .translate_unaccepted_terms_error import TranslateUnacceptedTermsError

# Union type for ReceiveTranslateStreamMessage
# Pydantic will attempt to validate against each type in order
ReceiveTranslateStreamMessage = Union[
    TranslateSessionStarted,
    TranslateStatus,
    TranslatePartialTranscript,
    TranslateFinalTranscript,
    TranslateTranslation,
    TranslateAudio,
    TranslateError,
    TranslateAuthError,
    TranslateRateLimitedError,
    TranslateQueueOverflowError,
    TranslateInputError,
    TranslateTranscriberError,
    TranslateTranslationError,
    TranslateAudioOutputError,
    TranslateQuotaExceededError,
    TranslatePaymentIssueError,
    TranslateUnacceptedTermsError,
]
# TypeAdapter for runtime validation of ReceiveTranslateStreamMessage
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

ReceiveTranslateStreamMessage_adapter: TypeAdapter[Any] = TypeAdapter(
    ReceiveTranslateStreamMessage
)
