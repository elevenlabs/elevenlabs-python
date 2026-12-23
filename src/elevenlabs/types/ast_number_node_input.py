from __future__ import annotations
import typing
from typing import Union
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .utils.base_model import BaseModel

AstNumberNodeInputType = typing.Union[typing.Literal["number_literal"], typing.Any]

# Union type for AstNumberNodeInputValue
# Pydantic will attempt to validate against each type in order
AstNumberNodeInputValue = Union[float, int]
# TypeAdapter for runtime validation of AstNumberNodeInputValue
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

AstNumberNodeInputValue_adapter: TypeAdapter[Any] = TypeAdapter(AstNumberNodeInputValue)


class AstNumberNodeInput(BaseModel):
    """AstNumberNodeInput

    :param type: type, defaults to None
    :type type: AstNumberNodeInputType, optional
    :param value: Value of this literal.
    :type value: AstNumberNodeInputValue
    """

    type: Optional[AstNumberNodeInputType] = Field(default=None)
    value: AstNumberNodeInputValue = Field(description="Value of this literal.")
