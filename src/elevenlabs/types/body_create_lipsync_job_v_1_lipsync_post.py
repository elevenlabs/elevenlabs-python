from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel

BodyCreateLipsyncJobV1LipsyncPostModelId = typing.Union[
    typing.Literal["eleven_lipsync_v1"], typing.Any
]


class BodyCreateLipsyncJobV1LipsyncPost(BaseModel):
    """BodyCreateLipsyncJobV1LipsyncPost

    :param video_file: The video to lipsync, of at most 3 GiB and 60 minutes. Provide this or `video_url`, not both., defaults to None
    :type video_file: bytes, optional
    :param video_url: Public HTTP(S) URL the video is fetched from server-side, subject to the same limits as `video_file`. Provide this or `video_file`, not both., defaults to None
    :type video_url: str, optional
    :param audio_file: Optional audio to lipsync the video to, replacing its own audio track: an audio file, or a video file whose audio track is used, of at most 3 GiB. It must not be longer than the video. Provide at most one of this or `audio_url`., defaults to None
    :type audio_file: bytes, optional
    :param audio_url: Public HTTP(S) URL of optional audio to lipsync the video to, fetched server-side, subject to the same limits as `audio_file`. Provide at most one of this or `audio_file`., defaults to None
    :type audio_url: str, optional
    :param model_id: Identifier of the lipsync model to use., defaults to None
    :type model_id: BodyCreateLipsyncJobV1LipsyncPostModelId, optional
    :param reference: Optional free-form string (at most 500 characters) to identify the job on your end. Stored and echoed back verbatim; it does not affect the lipsync., defaults to None
    :type reference: str, optional
    """

    video_file: Optional[bytes] = Field(
        default=None,
        description="The video to lipsync, of at most 3 GiB and 60 minutes. Provide this or `video_url`, not both.",
    )
    video_url: Optional[str] = Field(
        default=None,
        description="Public HTTP(S) URL the video is fetched from server-side, subject to the same limits as `video_file`. Provide this or `video_file`, not both.",
    )
    audio_file: Optional[bytes] = Field(
        default=None,
        description="Optional audio to lipsync the video to, replacing its own audio track: an audio file, or a video file whose audio track is used, of at most 3 GiB. It must not be longer than the video. Provide at most one of this or `audio_url`.",
    )
    audio_url: Optional[str] = Field(
        default=None,
        description="Public HTTP(S) URL of optional audio to lipsync the video to, fetched server-side, subject to the same limits as `audio_file`. Provide at most one of this or `audio_file`.",
    )
    model_id: Optional[BodyCreateLipsyncJobV1LipsyncPostModelId] = Field(
        default=None, description="Identifier of the lipsync model to use."
    )
    reference: Optional[str] = Field(
        default=None,
        description="Optional free-form string (at most 500 characters) to identify the job on your end. Stored and echoed back verbatim; it does not affect the lipsync.",
    )
