from __future__ import annotations
from typing import Union
from typing import List
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .template_input_reference import (
    TemplateInputReference,
    TemplateInputReference_adapter,
)
from .generation_reference import GenerationReference
from .static_asset_reference import StaticAssetReference
from .voice_reference import VoiceReference
from .inline_base_64_reference import InlineBase64Reference

# Union type for TemplateRunInputElement
# Pydantic will attempt to validate against each type in order
TemplateRunInputElement = Union[
    str,
    bool,
    int,
    float,
    GenerationReference,
    StaticAssetReference,
    VoiceReference,
    InlineBase64Reference,
    List[Any],
]
# TypeAdapter for runtime validation of TemplateRunInputElement
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

TemplateRunInputElement_adapter: TypeAdapter[Any] = TypeAdapter(TemplateRunInputElement)
