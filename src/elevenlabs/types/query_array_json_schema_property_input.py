from __future__ import annotations
import typing
from typing import Union
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .utils.base_model import BaseModel
from .literal_json_schema_property import LiteralJsonSchemaProperty
from .object_json_schema_property_input import ObjectJsonSchemaPropertyInput
from .array_json_schema_property_input import ArrayJsonSchemaPropertyInput
from .any_of_json_schema_property_input import AnyOfJsonSchemaPropertyInput

QueryArrayJsonSchemaPropertyInputPropertyKind = typing.Union[
    typing.Literal["array", "object"], typing.Any
]

QueryArrayJsonSchemaPropertyInputType = typing.Union[
    typing.Literal["array"], typing.Any
]

# Union type for QueryArrayJsonSchemaPropertyInputItems
# Pydantic will attempt to validate against each type in order
QueryArrayJsonSchemaPropertyInputItems = Union[
    LiteralJsonSchemaProperty,
    ObjectJsonSchemaPropertyInput,
    ArrayJsonSchemaPropertyInput,
    AnyOfJsonSchemaPropertyInput,
]
# TypeAdapter for runtime validation of QueryArrayJsonSchemaPropertyInputItems
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

QueryArrayJsonSchemaPropertyInputItems_adapter: TypeAdapter[Any] = TypeAdapter(
    QueryArrayJsonSchemaPropertyInputItems
)


class QueryArrayJsonSchemaPropertyInput(BaseModel):
    """A query param holding several literals, sent as a repeated key (?a=x&a=y).

    :param property_kind: property_kind, defaults to None
    :type property_kind: QueryArrayJsonSchemaPropertyInputPropertyKind, optional
    :param description: description, defaults to None
    :type description: str, optional
    :param dynamic_variable: When set, the entire parameter is populated from this dynamic variable at runtime. Mutually exclusive with description (LLM-provided value), constant_value, and is_omitted., defaults to None
    :type dynamic_variable: str, optional
    :param constant_value: When set, the entire array uses this constant value at runtime. Mutually exclusive with description (LLM-provided array), dynamic_variable, and is_omitted., defaults to None
    :type constant_value: List[Any], optional
    :param is_omitted: If true, this parameter will be completely omitted from the request. Only valid for optional parameters. Mutually exclusive with description, dynamic_variable, and constant_value., defaults to None
    :type is_omitted: bool, optional
    :param type: type
    :type type: QueryArrayJsonSchemaPropertyInputType
    :param items: Schema for each value; must be a string, number or boolean., defaults to None
    :type items: QueryArrayJsonSchemaPropertyInputItems, optional
    """

    property_kind: Optional[QueryArrayJsonSchemaPropertyInputPropertyKind] = Field(
        default=None
    )
    description: Optional[str] = Field(default=None)
    dynamic_variable: Optional[str] = Field(
        default=None,
        description="When set, the entire parameter is populated from this dynamic variable at runtime. Mutually exclusive with description (LLM-provided value), constant_value, and is_omitted.",
    )
    constant_value: Optional[List[Any]] = Field(
        default=None,
        description="When set, the entire array uses this constant value at runtime. Mutually exclusive with description (LLM-provided array), dynamic_variable, and is_omitted.",
    )
    is_omitted: Optional[bool] = Field(
        default=None,
        description="If true, this parameter will be completely omitted from the request. Only valid for optional parameters. Mutually exclusive with description, dynamic_variable, and constant_value.",
    )
    type: QueryArrayJsonSchemaPropertyInputType = Field(default="array")
    items: Optional[QueryArrayJsonSchemaPropertyInputItems] = Field(
        default=None,
        description="Schema for each value; must be a string, number or boolean.",
    )
