from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .rendered_user_memory_fact import RenderedUserMemoryFact


class RenderedUserMemoryEntity(BaseModel):
    """RenderedUserMemoryEntity

    :param id: ID of the entity, to delete it with everything known about it.
    :type id: str
    :param name: e.g. `Piotr N`. The user themselves is `user`.
    :type name: str
    :param type: e.g. `person`, `company`, `dog`.
    :type type: str
    :param is_user: Whether this is the user themselves.
    :type is_user: bool
    :param relations: How the user relates to it, e.g. `colleague`.
    :type relations: List[RenderedUserMemoryFact]
    :param facts: What holds about it until something replaces it.
    :type facts: List[RenderedUserMemoryFact]
    :param events: Things that happened once.
    :type events: List[RenderedUserMemoryFact]
    """

    id: str = Field(
        description="ID of the entity, to delete it with everything known about it."
    )
    name: str = Field(description="e.g. `Piotr N`. The user themselves is `user`.")
    type: str = Field(description="e.g. `person`, `company`, `dog`.")
    is_user: bool = Field(description="Whether this is the user themselves.")
    relations: List[RenderedUserMemoryFact] = Field(
        description="How the user relates to it, e.g. `colleague`."
    )
    facts: List[RenderedUserMemoryFact] = Field(
        description="What holds about it until something replaces it."
    )
    events: List[RenderedUserMemoryFact] = Field(
        description="Things that happened once."
    )
