from __future__ import annotations
from enum import Enum
from pydantic import Field
from typing import Optional
from typing import Any
from typing import cast as _typing_cast
from .utils.base_model import BaseModel


class FinalIsFinal(Enum):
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
        return list(map(lambda x: x.value, FinalIsFinal._member_map_.values()))


class Final(BaseModel):
    """Final

    :param is_final: Marks the end of the closing flush sequence.
    :type is_final: FinalIsFinal
    """

    is_final: FinalIsFinal = Field(
        default=_typing_cast("FinalIsFinal", True),
        description="Marks the end of the closing flush sequence.",
    )
