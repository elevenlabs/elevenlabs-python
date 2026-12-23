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
from .allowed_values import AllowedValues

Type11 = typing.Union[
    typing.Literal["boolean", "string", "integer", "number"], typing.Any
]


# Union type for DataCollectionJsonSchemaPropertyType
# Pydantic will attempt to validate against each type in order
DataCollectionJsonSchemaPropertyType = Union[str, List[str]]
# TypeAdapter for runtime validation of DataCollectionJsonSchemaPropertyType
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

DataCollectionJsonSchemaPropertyType_adapter: TypeAdapter[Any] = TypeAdapter(
    DataCollectionJsonSchemaPropertyType
)


# Union type for DataCollectionJsonSchemaPropertyConstantValue
# Pydantic will attempt to validate against each type in order
DataCollectionJsonSchemaPropertyConstantValue = Union[str, int, float, bool]
# TypeAdapter for runtime validation of DataCollectionJsonSchemaPropertyConstantValue
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

DataCollectionJsonSchemaPropertyConstantValue_adapter: TypeAdapter[Any] = TypeAdapter(
    DataCollectionJsonSchemaPropertyConstantValue
)


class DataCollectionJsonSchemaProperty(BaseModel):
    """Schema property for literal JSON types. IMPORTANT: Only ONE of the following fields can be set: description (LLM provides value), dynamic_variable (value from variable), is_system_provided (system provides value), constant_value (fixed value), or is_omitted (parameter is omitted). These are mutually exclusive.

    :param type: type
    :type type: DataCollectionJsonSchemaPropertyType
    :param description: The description of the property. When set, the LLM will provide the value based on this description. Mutually exclusive with dynamic_variable, is_system_provided, constant_value, and is_omitted., defaults to None
    :type description: str, optional
    :param enum: List of allowed string values for string type parameters, defaults to None
    :type enum: List[str], optional
    :param is_system_provided: If true, the value will be populated by the system at runtime. Used by API Integration Webhook tools for templating. Mutually exclusive with description, dynamic_variable, constant_value, and is_omitted., defaults to None
    :type is_system_provided: bool, optional
    :param dynamic_variable: The name of the dynamic variable to use for this property's value. Mutually exclusive with description, is_system_provided, constant_value, and is_omitted., defaults to None
    :type dynamic_variable: str, optional
    :param allowed_values: Server-side rejection guard for an LLM-provided value: the runtime rejects any value outside the permitted set this object names, and the set is not advertised to the LLM as an enum. Only supported when the value source is `description`; combining it with dynamic_variable, is_system_provided, constant_value, or is_omitted is rejected., defaults to None
    :type allowed_values: AllowedValues, optional
    :param allowed_values_dynamic_variable: DEPRECATED: use `allowed_values` instead. When set, the LLM provides the value but the runtime rejects any value not held by this dynamic variable (a single value, or a JSON array such as ["ws_alpha", "ws_beta"]). Use to let the LLM pick from a server-verified set (e.g. the IDs the current user is allowed to access). Requires description; mutually exclusive with dynamic_variable, is_system_provided, constant_value, and is_omitted., defaults to None
    :type allowed_values_dynamic_variable: str, optional
    :param constant_value: A constant value to use for this property. Mutually exclusive with description, dynamic_variable, is_system_provided, and is_omitted., defaults to None
    :type constant_value: DataCollectionJsonSchemaPropertyConstantValue, optional
    :param is_omitted: If true, this parameter will be completely omitted from the request. Only valid for optional parameters. Mutually exclusive with description, dynamic_variable, is_system_provided, and constant_value., defaults to None
    :type is_omitted: bool, optional
    """

    type: DataCollectionJsonSchemaPropertyType
    description: Optional[str] = Field(
        default=None,
        description="The description of the property. When set, the LLM will provide the value based on this description. Mutually exclusive with dynamic_variable, is_system_provided, constant_value, and is_omitted.",
    )
    enum: Optional[List[str]] = Field(
        default=None,
        description="List of allowed string values for string type parameters",
    )
    is_system_provided: Optional[bool] = Field(
        default=None,
        description="If true, the value will be populated by the system at runtime. Used by API Integration Webhook tools for templating. Mutually exclusive with description, dynamic_variable, constant_value, and is_omitted.",
    )
    dynamic_variable: Optional[str] = Field(
        default=None,
        description="The name of the dynamic variable to use for this property's value. Mutually exclusive with description, is_system_provided, constant_value, and is_omitted.",
    )
    allowed_values: Optional[AllowedValues] = Field(
        default=None,
        description="Server-side rejection guard for an LLM-provided value: the runtime rejects any value outside the permitted set this object names, and the set is not advertised to the LLM as an enum. Only supported when the value source is `description`; combining it with dynamic_variable, is_system_provided, constant_value, or is_omitted is rejected.",
    )
    allowed_values_dynamic_variable: Optional[str] = Field(
        default=None,
        description='DEPRECATED: use `allowed_values` instead. When set, the LLM provides the value but the runtime rejects any value not held by this dynamic variable (a single value, or a JSON array such as ["ws_alpha", "ws_beta"]). Use to let the LLM pick from a server-verified set (e.g. the IDs the current user is allowed to access). Requires description; mutually exclusive with dynamic_variable, is_system_provided, constant_value, and is_omitted.',
    )
    constant_value: Optional[DataCollectionJsonSchemaPropertyConstantValue] = Field(
        default=None,
        description="A constant value to use for this property. Mutually exclusive with description, dynamic_variable, is_system_provided, and is_omitted.",
    )
    is_omitted: Optional[bool] = Field(
        default=None,
        description="If true, this parameter will be completely omitted from the request. Only valid for optional parameters. Mutually exclusive with description, dynamic_variable, is_system_provided, and constant_value.",
    )
