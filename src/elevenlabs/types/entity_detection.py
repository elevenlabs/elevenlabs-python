from __future__ import annotations
from typing import Union
from typing import List
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter

# Union type for EntityDetection
# Pydantic will attempt to validate against each type in order
EntityDetection = Union[str, List[str]]
# TypeAdapter for runtime validation of EntityDetection
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

EntityDetection_adapter: TypeAdapter[Any] = TypeAdapter(EntityDetection)
