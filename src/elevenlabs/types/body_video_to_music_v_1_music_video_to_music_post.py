from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .music_model_id import MusicModelId


class BodyVideoToMusicV1MusicVideoToMusicPost(BaseModel):
    """BodyVideoToMusicV1MusicVideoToMusicPost

    :param videos: One or more video files sent via FormData array (multipart/form-data). They will be combined into one codec in order. A maximum of 10 videos is allowed, where the total size of the combined video is limited to 200MB. In total, the video can be up to 600 seconds long. Note that combining multiple videos may increase the request duration significantly. If possible, combine the videos beforehand.
    :type videos: List[bytes]
    :param description: Optional text description of the music you want. A maximum of 4100 characters is allowed., defaults to None
    :type description: str, optional
    :param tags: Optional list of style tags (e.g. ['upbeat', 'cinematic']). A maximum of 10 tags is allowed., defaults to None
    :type tags: List[str], optional
    :param model_id: model_id, defaults to None
    :type model_id: MusicModelId, optional
    :param add_sfx: When true, incorporate SFX cues from the video., defaults to None
    :type add_sfx: bool, optional
    :param separate_tracks: When true, return a ZIP with separate music and SFX audio tracks instead of a single mixed file. Use this for more flexibility to layer the tracks., defaults to None
    :type separate_tracks: bool, optional
    :param use_audio_as_reference: When true, analyze the video's audio track and use its genres, BPM, instrumentation, mood, and arc as reference characteristics for music generation., defaults to None
    :type use_audio_as_reference: bool, optional
    :param finetune_id: The ID of the finetune to use for the generation, defaults to None
    :type finetune_id: str, optional
    :param finetune_strength: How strongly the finetune influences the generation, where 1 is the strongest.., defaults to None
    :type finetune_strength: float, optional
    :param sign_with_c_2_pa: Whether to sign the generated song with C2PA. Applicable only for mp3 files., defaults to None
    :type sign_with_c_2_pa: bool, optional
    """

    videos: List[bytes] = Field(
        description="One or more video files sent via FormData array (multipart/form-data). They will be combined into one codec in order. A maximum of 10 videos is allowed, where the total size of the combined video is limited to 200MB. In total, the video can be up to 600 seconds long. Note that combining multiple videos may increase the request duration significantly. If possible, combine the videos beforehand."
    )
    description: Optional[str] = Field(
        default=None,
        description="Optional text description of the music you want. A maximum of 4100 characters is allowed.",
    )
    tags: Optional[List[str]] = Field(
        default=None,
        description="Optional list of style tags (e.g. ['upbeat', 'cinematic']). A maximum of 10 tags is allowed.",
    )
    model_id: Optional[MusicModelId] = Field(default=None)
    add_sfx: Optional[bool] = Field(
        default=None, description="When true, incorporate SFX cues from the video."
    )
    separate_tracks: Optional[bool] = Field(
        default=None,
        description="When true, return a ZIP with separate music and SFX audio tracks instead of a single mixed file. Use this for more flexibility to layer the tracks.",
    )
    use_audio_as_reference: Optional[bool] = Field(
        default=None,
        description="When true, analyze the video's audio track and use its genres, BPM, instrumentation, mood, and arc as reference characteristics for music generation.",
    )
    finetune_id: Optional[str] = Field(
        default=None, description="The ID of the finetune to use for the generation"
    )
    finetune_strength: Optional[float] = Field(
        default=None,
        description="How strongly the finetune influences the generation, where 1 is the strongest..",
    )
    sign_with_c_2_pa: Optional[bool] = Field(
        validation_alias="sign_with_c2pa",
        serialization_alias="sign_with_c2pa",
        default=None,
        description="Whether to sign the generated song with C2PA. Applicable only for mp3 files.",
    )
