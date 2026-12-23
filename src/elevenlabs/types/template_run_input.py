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
from .template_run_input_element import (
    TemplateRunInputElement,
    TemplateRunInputElement_adapter,
)

# Union type for TemplateRunInput
# Pydantic will attempt to validate against each type in order
TemplateRunInput = Union[
    str,
    bool,
    int,
    float,
    GenerationReference,
    StaticAssetReference,
    VoiceReference,
    InlineBase64Reference,
    List[TemplateRunInputElement],
]
# TypeAdapter for runtime validation of TemplateRunInput
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

TemplateRunInput_adapter: TypeAdapter[Any] = TypeAdapter(TemplateRunInput)
