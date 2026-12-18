from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from typing import TYPE_CHECKING
from .utils.base_model import BaseModel

if TYPE_CHECKING:
    from .object_json_schema_property_output import ObjectJsonSchemaPropertyOutput


class AnyOfJsonSchemaPropertyOutput(BaseModel):
    """AnyOfJsonSchemaPropertyOutput

    :param any_of: The object shapes the value can take.
    :type any_of: List[ObjectJsonSchemaPropertyOutput]
    :param discriminator: The property every branch declares as a required string with a single enum value; that value names the branch.
    :type discriminator: str
    :param description: What the value is, for the LLM., defaults to None
    :type description: str, optional
    """

    any_of: List[ObjectJsonSchemaPropertyOutput] = Field(
        description="The object shapes the value can take."
    )
    discriminator: str = Field(
        description="The property every branch declares as a required string with a single enum value; that value names the branch."
    )
    description: Optional[str] = Field(
        default=None, description="What the value is, for the LLM."
    )


# Note: This model has circular dependencies with: object_json_schema_property_output
# Forward references will be resolved when model_rebuild() is called from models/__init__.py


from . import _complete_models

_complete_models(AnyOfJsonSchemaPropertyOutput)
