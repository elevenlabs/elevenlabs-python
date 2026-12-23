from __future__ import annotations
from typing import Union
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .utils.base_model import BaseModel
from .song_metadata import SongMetadata
from .word_timestamp import WordTimestamp
from .music_prompt import MusicPrompt
from .composition_plan import CompositionPlan

# Union type for DetailedMusicResponseCompositionPlan
# Pydantic will attempt to validate against each type in order
DetailedMusicResponseCompositionPlan = Union[MusicPrompt, CompositionPlan]
# TypeAdapter for runtime validation of DetailedMusicResponseCompositionPlan
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

DetailedMusicResponseCompositionPlan_adapter: TypeAdapter[Any] = TypeAdapter(
    DetailedMusicResponseCompositionPlan
)


class DetailedMusicResponse(BaseModel):
    """Response model for structured music generation endpoint

    :param composition_plan: The composition plan used to generate the song
    :type composition_plan: DetailedMusicResponseCompositionPlan
    :param song_metadata: song_metadata
    :type song_metadata: SongMetadata
    :param words_timestamps: The timestamps of the words in the generated song
    :type words_timestamps: List[WordTimestamp]
    :param waveform_visual: A low-resolution waveform of the generated song, for showing a preview of it. Holds 4 values per second of audio, from -1000 to 1000. Stereo is mixed down to a single channel. Only present if `with_waveform_visual` was True in the request body., defaults to None
    :type waveform_visual: List[int], optional
    """

    composition_plan: DetailedMusicResponseCompositionPlan = Field(
        description="The composition plan used to generate the song"
    )
    song_metadata: SongMetadata
    words_timestamps: Optional[List[WordTimestamp]] = Field(
        description="The timestamps of the words in the generated song"
    )
    waveform_visual: Optional[List[int]] = Field(
        default=None,
        description="A low-resolution waveform of the generated song, for showing a preview of it. Holds 4 values per second of audio, from -1000 to 1000. Stereo is mixed down to a single channel. Only present if `with_waveform_visual` was True in the request body.",
    )
