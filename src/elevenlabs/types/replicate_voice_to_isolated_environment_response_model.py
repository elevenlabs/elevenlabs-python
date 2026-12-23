from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class ReplicateVoiceToIsolatedEnvironmentResponseModel(BaseModel):
    """ReplicateVoiceToIsolatedEnvironmentResponseModel

    :param voice_id: Voice ID of the replicated voice in the target residency.
    :type voice_id: str
    """

    voice_id: str = Field(
        description="Voice ID of the replicated voice in the target residency."
    )
