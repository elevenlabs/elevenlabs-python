from __future__ import annotations
from enum import Enum
from typing import Any


class DubbingLiveInputNumChannels(int, Enum):
    """An enumeration representing different categories.

    :cvar _1: 1
    :vartype _1: int
    :cvar _2: 2
    :vartype _2: int
    """

    _1 = 1
    _2 = 2

    @staticmethod
    def list():
        """Lists all enum values.

        :return: A list of all enum values.
        :rtype: list
        """
        return list(
            map(lambda x: x.value, DubbingLiveInputNumChannels._member_map_.values())
        )
