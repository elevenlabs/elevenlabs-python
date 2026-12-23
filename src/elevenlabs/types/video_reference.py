from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Literal
from pydantic import Field
from .generation_reference import GenerationReference
from .static_asset_reference import StaticAssetReference
from .inline_video_reference import InlineVideoReference


# fernMode variant type for a shared-component member of VideoReference
class VideoReference_Generation(GenerationReference):
    type: Literal["generation"] = Field(default="generation")


# fernMode variant type for a shared-component member of VideoReference
class VideoReference_Asset(StaticAssetReference):
    type: Literal["asset"] = Field(default="asset")


# fernMode variant type for a shared-component member of VideoReference
class VideoReference_InlineBase64(InlineVideoReference):
    type: Literal["inline_base64"] = Field(default="inline_base64")


# Union type for VideoReference
# Pydantic selects the member by the value of its "type" field
VideoReference = Annotated[
    Union[VideoReference_Generation, VideoReference_Asset, VideoReference_InlineBase64],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of VideoReference
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

VideoReference_adapter: TypeAdapter[Any] = TypeAdapter(VideoReference)
