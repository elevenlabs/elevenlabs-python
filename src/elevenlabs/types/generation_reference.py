from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

GenerationReferenceType = typing.Union[typing.Literal["generation"], typing.Any]


class GenerationReference(BaseModel):
    """The output of a prior generation on this API.

    :param type: type
    :type type: GenerationReferenceType
    :param generation_id: The ID of the generation whose output to use, as returned when the generation was created.
    :type generation_id: str
    """

    type: GenerationReferenceType = Field(default="generation")
    generation_id: str = Field(
        description="The ID of the generation whose output to use, as returned when the generation was created."
    )
