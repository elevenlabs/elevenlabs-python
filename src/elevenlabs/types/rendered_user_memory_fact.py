from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class RenderedUserMemoryFact(BaseModel):
    """RenderedUserMemoryFact

    :param id: ID of the fact, to delete it on its own.
    :type id: str
    :param attribute: What the fact is about, e.g. `diet`.
    :type attribute: str
    :param text: The fact itself, e.g. `Is vegetarian.`
    :type text: str
    :param valid_from: When it became true, or for an event when it happened., defaults to None
    :type valid_from: str, optional
    :param valid_to: When it stopped being true., defaults to None
    :type valid_to: str, optional
    :param learned_at_unix_secs: When agents learned it.
    :type learned_at_unix_secs: int
    :param invalidated_at_unix_secs: When agents stopped believing it. Unset while still believed., defaults to None
    :type invalidated_at_unix_secs: int, optional
    :param reference_count: How many times the user has said it.
    :type reference_count: int
    :param last_seen_conversation_id: The latest conversation in which the user said it.
    :type last_seen_conversation_id: str
    """

    id: str = Field(description="ID of the fact, to delete it on its own.")
    attribute: str = Field(description="What the fact is about, e.g. `diet`.")
    text: str = Field(description="The fact itself, e.g. `Is vegetarian.`")
    valid_from: Optional[str] = Field(
        default=None,
        description="When it became true, or for an event when it happened.",
    )
    valid_to: Optional[str] = Field(
        default=None, description="When it stopped being true."
    )
    learned_at_unix_secs: int = Field(description="When agents learned it.")
    invalidated_at_unix_secs: Optional[int] = Field(
        default=None,
        description="When agents stopped believing it. Unset while still believed.",
    )
    reference_count: int = Field(description="How many times the user has said it.")
    last_seen_conversation_id: str = Field(
        description="The latest conversation in which the user said it."
    )
