from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Literal
from pydantic import Field
from .generation_reference import GenerationReference
from .static_asset_reference import StaticAssetReference
from .inline_image_reference import InlineImageReference


# fernMode variant type for a shared-component member of ImageReference
class ImageReference_Generation(GenerationReference):
    type: Literal["generation"] = Field(default="generation")


# fernMode variant type for a shared-component member of ImageReference
class ImageReference_Asset(StaticAssetReference):
    type: Literal["asset"] = Field(default="asset")


# fernMode variant type for a shared-component member of ImageReference
class ImageReference_InlineBase64(InlineImageReference):
    type: Literal["inline_base64"] = Field(default="inline_base64")


# Union type for ImageReference
# Pydantic selects the member by the value of its "type" field
ImageReference = Annotated[
    Union[ImageReference_Generation, ImageReference_Asset, ImageReference_InlineBase64],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of ImageReference
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

ImageReference_adapter: TypeAdapter[Any] = TypeAdapter(ImageReference)
