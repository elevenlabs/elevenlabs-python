from __future__ import annotations
import typing
from typing import Union
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import TYPE_CHECKING
from typing import Dict
from .utils.base_model import BaseModel
from .required_constraints import RequiredConstraints
from .literal_json_schema_property import LiteralJsonSchemaProperty

if TYPE_CHECKING:
    from .array_json_schema_property_output import ArrayJsonSchemaPropertyOutput
    from .any_of_json_schema_property_output import AnyOfJsonSchemaPropertyOutput


class ObjectJsonSchemaPropertyOutput(BaseModel):
    """ObjectJsonSchemaPropertyOutput

    :param description: description, defaults to None
    :type description: str, optional
    :param dynamic_variable: When set, the entire parameter is populated from this dynamic variable at runtime. Mutually exclusive with description (LLM-provided value), constant_value, and is_omitted., defaults to None
    :type dynamic_variable: str, optional
    :param constant_value: When set, the entire object uses this constant JSON value at runtime. Mutually exclusive with description (LLM-provided object), dynamic_variable, and is_omitted., defaults to None
    :type constant_value: Dict[str, Any], optional
    :param is_omitted: If true, this parameter will be completely omitted from the request. Only valid for optional parameters. Mutually exclusive with description, dynamic_variable, and constant_value., defaults to None
    :type is_omitted: bool, optional
    :param type: type, defaults to None
    :type type: ObjectJsonSchemaPropertyOutputType, optional
    :param required: required, defaults to None
    :type required: List[str], optional
    :param properties: properties, defaults to None
    :type properties: Dict[str, ObjectJsonSchemaPropertyOutputPropertiesValue], optional
    :param required_constraints: required_constraints, defaults to None
    :type required_constraints: RequiredConstraints, optional
    :param additional_properties: Makes the object a map: the LLM may add keys beyond `properties`, and each of their values follows this schema, which the LLM must fill. Only for an LLM-provided nested object; ignored on a tool's top-level schema., defaults to None
    :type additional_properties: ObjectJsonSchemaPropertyOutputAdditionalProperties, optional
    """

    description: Optional[str] = Field(default=None)
    dynamic_variable: Optional[str] = Field(
        default=None,
        description="When set, the entire parameter is populated from this dynamic variable at runtime. Mutually exclusive with description (LLM-provided value), constant_value, and is_omitted.",
    )
    constant_value: Optional[Dict[str, Any]] = Field(
        default=None,
        description="When set, the entire object uses this constant JSON value at runtime. Mutually exclusive with description (LLM-provided object), dynamic_variable, and is_omitted.",
    )
    is_omitted: Optional[bool] = Field(
        default=None,
        description="If true, this parameter will be completely omitted from the request. Only valid for optional parameters. Mutually exclusive with description, dynamic_variable, and constant_value.",
    )
    type: Optional[ObjectJsonSchemaPropertyOutputType] = Field(default=None)
    required: Optional[List[str]] = Field(default=None)
    properties: Optional[Dict[str, ObjectJsonSchemaPropertyOutputPropertiesValue]] = (
        Field(default=None)
    )
    required_constraints: Optional[RequiredConstraints] = Field(default=None)
    additional_properties: Optional[
        ObjectJsonSchemaPropertyOutputAdditionalProperties
    ] = Field(
        default=None,
        description="Makes the object a map: the LLM may add keys beyond `properties`, and each of their values follows this schema, which the LLM must fill. Only for an LLM-provided nested object; ignored on a tool's top-level schema.",
    )


ObjectJsonSchemaPropertyOutputType = typing.Union[typing.Literal["object"], typing.Any]

# Union type for ObjectJsonSchemaPropertyOutputPropertiesValue
# Pydantic will attempt to validate against each type in order
ObjectJsonSchemaPropertyOutputPropertiesValue = Union[
    LiteralJsonSchemaProperty,
    ObjectJsonSchemaPropertyOutput,
    "ArrayJsonSchemaPropertyOutput",
    "AnyOfJsonSchemaPropertyOutput",
]
# TypeAdapter for runtime validation of ObjectJsonSchemaPropertyOutputPropertiesValue
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter


class _ObjectJsonSchemaPropertyOutputPropertiesValueAdapterProxy:
    _adapter = None

    def __getattr__(self, attr):
        if _ObjectJsonSchemaPropertyOutputPropertiesValueAdapterProxy._adapter is None:
            from . import ArrayJsonSchemaPropertyOutput, AnyOfJsonSchemaPropertyOutput

            _ObjectJsonSchemaPropertyOutputPropertiesValueAdapterProxy._adapter = (
                TypeAdapter(ObjectJsonSchemaPropertyOutputPropertiesValue)
            )
        return getattr(
            _ObjectJsonSchemaPropertyOutputPropertiesValueAdapterProxy._adapter, attr
        )


ObjectJsonSchemaPropertyOutputPropertiesValue_adapter = (
    _ObjectJsonSchemaPropertyOutputPropertiesValueAdapterProxy()
)


# Union type for ObjectJsonSchemaPropertyOutputAdditionalProperties
# Pydantic will attempt to validate against each type in order
ObjectJsonSchemaPropertyOutputAdditionalProperties = Union[
    LiteralJsonSchemaProperty,
    ObjectJsonSchemaPropertyOutput,
    "ArrayJsonSchemaPropertyOutput",
    "AnyOfJsonSchemaPropertyOutput",
]
# TypeAdapter for runtime validation of ObjectJsonSchemaPropertyOutputAdditionalProperties
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter


class _ObjectJsonSchemaPropertyOutputAdditionalPropertiesAdapterProxy:
    _adapter = None

    def __getattr__(self, attr):
        if (
            _ObjectJsonSchemaPropertyOutputAdditionalPropertiesAdapterProxy._adapter
            is None
        ):
            from . import ArrayJsonSchemaPropertyOutput, AnyOfJsonSchemaPropertyOutput

            _ObjectJsonSchemaPropertyOutputAdditionalPropertiesAdapterProxy._adapter = (
                TypeAdapter(ObjectJsonSchemaPropertyOutputAdditionalProperties)
            )
        return getattr(
            _ObjectJsonSchemaPropertyOutputAdditionalPropertiesAdapterProxy._adapter,
            attr,
        )


ObjectJsonSchemaPropertyOutputAdditionalProperties_adapter = (
    _ObjectJsonSchemaPropertyOutputAdditionalPropertiesAdapterProxy()
)


# Rebuild model to resolve forward references from submodels
try:
    ObjectJsonSchemaPropertyOutput.model_rebuild()
except NameError:
    # A member of an import cycle is only imported under TYPE_CHECKING, so some forward refs
    # cannot resolve this early. The batched model_rebuild(_types_namespace=...) in
    # models/__init__.py resolves them once every model is loaded.
    #
    # NameError, not Exception: pydantic raises PydanticUndefinedAnnotation for an unresolved
    # forward reference and that subclasses NameError, so this catches exactly the expected case
    # and leaves a genuine error (a bad field type, a missing import) loud.
    pass


# Note: This model has circular dependencies with: object_json_schema_property_output, array_json_schema_property_output, any_of_json_schema_property_output
# Forward references will be resolved when model_rebuild() is called from models/__init__.py


from . import _complete_models

_complete_models(ObjectJsonSchemaPropertyOutput)
