from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Literal
from pydantic import Field
from .generation_reference import GenerationReference
from .static_asset_reference import StaticAssetReference
from .inline_audio_reference import InlineAudioReference


# fernMode variant type for a shared-component member of AudioReference
class AudioReference_Generation(GenerationReference):
    type: Literal["generation"] = Field(default="generation")


# fernMode variant type for a shared-component member of AudioReference
class AudioReference_Asset(StaticAssetReference):
    type: Literal["asset"] = Field(default="asset")


# fernMode variant type for a shared-component member of AudioReference
class AudioReference_InlineBase64(InlineAudioReference):
    type: Literal["inline_base64"] = Field(default="inline_base64")


# Union type for AudioReference
# Pydantic selects the member by the value of its "type" field
AudioReference = Annotated[
    Union[AudioReference_Generation, AudioReference_Asset, AudioReference_InlineBase64],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of AudioReference
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

AudioReference_adapter: TypeAdapter[Any] = TypeAdapter(AudioReference)
