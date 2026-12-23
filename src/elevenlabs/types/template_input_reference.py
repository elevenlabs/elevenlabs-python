from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Literal
from pydantic import Field
from .generation_reference import GenerationReference
from .static_asset_reference import StaticAssetReference
from .voice_reference import VoiceReference
from .inline_base_64_reference import InlineBase64Reference


# fernMode variant type for a shared-component member of TemplateInputReference
class TemplateInputReference_Generation(GenerationReference):
    type: Literal["generation"] = Field(default="generation")


# fernMode variant type for a shared-component member of TemplateInputReference
class TemplateInputReference_Asset(StaticAssetReference):
    type: Literal["asset"] = Field(default="asset")


# fernMode variant type for a shared-component member of TemplateInputReference
class TemplateInputReference_Voice(VoiceReference):
    type: Literal["voice"] = Field(default="voice")


# fernMode variant type for a shared-component member of TemplateInputReference
class TemplateInputReference_InlineBase64(InlineBase64Reference):
    type: Literal["inline_base64"] = Field(default="inline_base64")


# Union type for TemplateInputReference
# Pydantic selects the member by the value of its "type" field
TemplateInputReference = Annotated[
    Union[
        TemplateInputReference_Generation,
        TemplateInputReference_Asset,
        TemplateInputReference_Voice,
        TemplateInputReference_InlineBase64,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of TemplateInputReference
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

TemplateInputReference_adapter: TypeAdapter[Any] = TypeAdapter(TemplateInputReference)
