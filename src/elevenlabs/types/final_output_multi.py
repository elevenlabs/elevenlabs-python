from __future__ import annotations
from enum import Enum
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class FinalOutputMultiIsFinal(Enum):
    """An enumeration representing different categories.

    :cvar TRUE: True
    :vartype TRUE: str
    """

    TRUE = True

    @staticmethod
    def list():
        """Lists all enum values.

        :return: A list of all enum values.
        :rtype: list
        """
        return list(
            map(lambda x: x.value, FinalOutputMultiIsFinal._member_map_.values())
        )


class FinalOutputMulti(BaseModel):
    """FinalOutputMulti

    :param is_final: Indicates the generation is complete. When true, audio is null., defaults to None
    :type is_final: FinalOutputMultiIsFinal, optional
    :param context_id: context_id, defaults to None
    :type context_id: str, optional
    """

    is_final: Optional[FinalOutputMultiIsFinal] = Field(
        default=None,
        description="Indicates the generation is complete. When true, audio is null.",
    )
    context_id: Optional[str] = Field(default=None)
