from __future__ import annotations
from typing import Union
from typing import List
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter

# Union type for EntityRedaction
# Pydantic will attempt to validate against each type in order
EntityRedaction = Union[str, List[str]]
# TypeAdapter for runtime validation of EntityRedaction
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

EntityRedaction_adapter: TypeAdapter[Any] = TypeAdapter(EntityRedaction)
