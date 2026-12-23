from __future__ import annotations
import typing
from typing import Union
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .utils.base_model import BaseModel

AstNumberNodeOutputType = typing.Union[typing.Literal["number_literal"], typing.Any]

# Union type for AstNumberNodeOutputValue
# Pydantic will attempt to validate against each type in order
AstNumberNodeOutputValue = Union[float, int]
# TypeAdapter for runtime validation of AstNumberNodeOutputValue
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

AstNumberNodeOutputValue_adapter: TypeAdapter[Any] = TypeAdapter(
    AstNumberNodeOutputValue
)


class AstNumberNodeOutput(BaseModel):
    """AstNumberNodeOutput

    :param type: type
    :type type: AstNumberNodeOutputType
    :param value: Value of this literal.
    :type value: AstNumberNodeOutputValue
    """

    type: AstNumberNodeOutputType = Field(default="number_literal")
    value: AstNumberNodeOutputValue = Field(description="Value of this literal.")
