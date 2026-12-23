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
from .query_array_json_schema_property_output import QueryArrayJsonSchemaPropertyOutput

# Union type for QueryParamsJsonSchemaOutputPropertiesValue
# Pydantic will attempt to validate against each type in order
QueryParamsJsonSchemaOutputPropertiesValue = Union[
    LiteralJsonSchemaProperty, QueryArrayJsonSchemaPropertyOutput
]
# TypeAdapter for runtime validation of QueryParamsJsonSchemaOutputPropertiesValue
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

QueryParamsJsonSchemaOutputPropertiesValue_adapter: TypeAdapter[Any] = TypeAdapter(
    QueryParamsJsonSchemaOutputPropertiesValue
)


class QueryParamsJsonSchemaOutput(BaseModel):
    """QueryParamsJsonSchemaOutput

    :param properties: properties
    :type properties: Dict[str, QueryParamsJsonSchemaOutputPropertiesValue]
    :param required: required, defaults to None
    :type required: List[str], optional
    """

    properties: Dict[str, QueryParamsJsonSchemaOutputPropertiesValue]
    required: Optional[List[str]] = Field(default=None)
