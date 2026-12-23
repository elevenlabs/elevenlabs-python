from __future__ import annotations
from typing import Union
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .music_prompt import MusicPrompt
from .composition_plan import CompositionPlan

# Union type for CreateCompositionPlanResponse
# Pydantic will attempt to validate against each type in order
CreateCompositionPlanResponse = Union[MusicPrompt, CompositionPlan]
# TypeAdapter for runtime validation of CreateCompositionPlanResponse
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

CreateCompositionPlanResponse_adapter: TypeAdapter[Any] = TypeAdapter(
    CreateCompositionPlanResponse
)
