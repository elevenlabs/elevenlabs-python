from __future__ import annotations
from typing import Union
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Dict
from .utils.base_model import BaseModel
from .literal_json_schema_property import LiteralJsonSchemaProperty
from .query_array_json_schema_property_input import QueryArrayJsonSchemaPropertyInput

# Union type for QueryParamsJsonSchemaInputPropertiesValue
# Pydantic will attempt to validate against each type in order
QueryParamsJsonSchemaInputPropertiesValue = Union[
    LiteralJsonSchemaProperty, QueryArrayJsonSchemaPropertyInput
]
# TypeAdapter for runtime validation of QueryParamsJsonSchemaInputPropertiesValue
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

QueryParamsJsonSchemaInputPropertiesValue_adapter: TypeAdapter[Any] = TypeAdapter(
    QueryParamsJsonSchemaInputPropertiesValue
)


class QueryParamsJsonSchemaInput(BaseModel):
    """QueryParamsJsonSchemaInput

    :param properties: properties
    :type properties: Dict[str, QueryParamsJsonSchemaInputPropertiesValue]
    :param required: required, defaults to None
    :type required: List[str], optional
    """

    properties: Dict[str, QueryParamsJsonSchemaInputPropertiesValue]
    required: Optional[List[str]] = Field(default=None)
