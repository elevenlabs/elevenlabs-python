from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class ReplicateVoiceToIsolatedEnvironmentRequestModel(BaseModel):
    """ReplicateVoiceToIsolatedEnvironmentRequestModel

    :param target_workspace_id: ID of the workspace to replicate the voice into. It must belong to the same consolidated billing group as the calling workspace; the target's data residency is derived from that link.
    :type target_workspace_id: str
    :param preserve_voice_id: When true (default) the replicated voice keeps the same voice ID in the target residency; set to false to assign a new voice ID., defaults to None
    :type preserve_voice_id: bool, optional
    """

    target_workspace_id: str = Field(
        description="ID of the workspace to replicate the voice into. It must belong to the same consolidated billing group as the calling workspace; the target's data residency is derived from that link."
    )
    preserve_voice_id: Optional[bool] = Field(
        default=None,
        description="When true (default) the replicated voice keeps the same voice ID in the target residency; set to false to assign a new voice ID.",
    )
