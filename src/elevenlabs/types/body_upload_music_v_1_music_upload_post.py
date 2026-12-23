from __future__ import annotations
from typing import Union
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .utils.base_model import BaseModel
from .music_model_id import MusicModelId

# Union type for BodyUploadMusicV1MusicUploadPostExtractCompositionPlan
# Pydantic will attempt to validate against each type in order
BodyUploadMusicV1MusicUploadPostExtractCompositionPlan = Union[bool, str]
# TypeAdapter for runtime validation of BodyUploadMusicV1MusicUploadPostExtractCompositionPlan
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

BodyUploadMusicV1MusicUploadPostExtractCompositionPlan_adapter: TypeAdapter[Any] = (
    TypeAdapter(BodyUploadMusicV1MusicUploadPostExtractCompositionPlan)
)


class BodyUploadMusicV1MusicUploadPost(BaseModel):
    """BodyUploadMusicV1MusicUploadPost

    :param file: The audio file to upload.
    :type file: bytes
    :param extract_composition_plan: Whether to generate and return the composition plan for the uploaded song. Pass a model id (`music_v1`, `music_v2` or `music_v2_5`) to control which composition plan format is returned. Passing `true`/`false` is deprecated; `true` defaults to the `music_v1` plan format. Enabling this will increase the latency., defaults to None
    :type extract_composition_plan: BodyUploadMusicV1MusicUploadPostExtractCompositionPlan, optional
    :param with_timestamps: Whether to transcribe the uploaded song and return word-level timestamps. If True, the response will include words_timestamps but will increase the latency., defaults to None
    :type with_timestamps: bool, optional
    :param with_waveform_visual: Whether to return the visual waveform of the uploaded song., defaults to None
    :type with_waveform_visual: bool, optional
    """

    file: bytes = Field(description="The audio file to upload.")
    extract_composition_plan: Optional[
        BodyUploadMusicV1MusicUploadPostExtractCompositionPlan
    ] = Field(
        default=None,
        description="Whether to generate and return the composition plan for the uploaded song. Pass a model id (`music_v1`, `music_v2` or `music_v2_5`) to control which composition plan format is returned. Passing `true`/`false` is deprecated; `true` defaults to the `music_v1` plan format. Enabling this will increase the latency.",
    )
    with_timestamps: Optional[bool] = Field(
        default=None,
        description="Whether to transcribe the uploaded song and return word-level timestamps. If True, the response will include words_timestamps but will increase the latency.",
    )
    with_waveform_visual: Optional[bool] = Field(
        default=None,
        description="Whether to return the visual waveform of the uploaded song.",
    )
