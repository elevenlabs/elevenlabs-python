from __future__ import annotations
from typing import Union
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .utils.base_model import BaseModel
from .withheld import Withheld

# Union type for PermittedPositionX
# Pydantic will attempt to validate against each type in order
PermittedPositionX = Union[float, Withheld]
# TypeAdapter for runtime validation of PermittedPositionX
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedPositionX_adapter: TypeAdapter[Any] = TypeAdapter(PermittedPositionX)


# Union type for PermittedPositionY
# Pydantic will attempt to validate against each type in order
PermittedPositionY = Union[float, Withheld]
# TypeAdapter for runtime validation of PermittedPositionY
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedPositionY_adapter: TypeAdapter[Any] = TypeAdapter(PermittedPositionY)


class PermittedPosition(BaseModel):
    """PermittedPosition

    :param x: x
    :type x: PermittedPositionX
    :param y: y
    :type y: PermittedPositionY
    """

    x: PermittedPositionX
    y: PermittedPositionY
