from __future__ import annotations
from enum import Enum
from pydantic import Field
from typing import Optional
from typing import Any
from typing import cast as _typing_cast
from .utils.base_model import BaseModel


class FinalMultiIsFinal(Enum):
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
        return list(map(lambda x: x.value, FinalMultiIsFinal._member_map_.values()))


class FinalMulti(BaseModel):
    """FinalMulti

    :param is_final: Marks the end of the closing flush sequence.
    :type is_final: FinalMultiIsFinal
    :param context_id: Identifies which context this response belongs to. Only set on the multi-context endpoint; omitted (None) on the single-context endpoint., defaults to None
    :type context_id: str, optional
    """

    is_final: FinalMultiIsFinal = Field(
        default=_typing_cast("FinalMultiIsFinal", True),
        description="Marks the end of the closing flush sequence.",
    )
    context_id: Optional[str] = Field(
        default=None,
        description="Identifies which context this response belongs to. Only set on the multi-context endpoint; omitted (None) on the single-context endpoint.",
    )
