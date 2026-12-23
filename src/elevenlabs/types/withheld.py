from __future__ import annotations
from enum import Enum
from pydantic import Field
from typing import Optional
from typing import Any
from typing import cast as _typing_cast
from .utils.base_model import BaseModel


class WithheldWithheld(Enum):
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
        return list(map(lambda x: x.value, WithheldWithheld._member_map_.values()))


class Withheld(BaseModel):
    """Stands in for a value the caller is not permitted to view.

    :param withheld: withheld
    :type withheld: WithheldWithheld
    """

    withheld: WithheldWithheld = Field(default=_typing_cast("WithheldWithheld", True))
