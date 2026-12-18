from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class AgentHoldAudioConfig(BaseModel):
    """Custom hold audio played on loop to callers waiting in the agent's queue. Set by uploading a file through the agent hold-audio endpoint. Values sent in agent create or update requests are ignored.

    :param audio_path: Storage path of the uploaded clip
    :type audio_path: str
    :param audio_url: Public CDN URL of the uploaded clip
    :type audio_url: str
    :param original_filename: Filename of the uploaded clip as provided by the user
    :type original_filename: str
    :param duration_secs: Duration of the uploaded clip in seconds
    :type duration_secs: float
    :param size_bytes: Size of the uploaded clip in bytes
    :type size_bytes: int
    """

    audio_path: str = Field(description="Storage path of the uploaded clip")
    audio_url: str = Field(description="Public CDN URL of the uploaded clip")
    original_filename: str = Field(
        description="Filename of the uploaded clip as provided by the user"
    )
    duration_secs: float = Field(description="Duration of the uploaded clip in seconds")
    size_bytes: int = Field(description="Size of the uploaded clip in bytes")
