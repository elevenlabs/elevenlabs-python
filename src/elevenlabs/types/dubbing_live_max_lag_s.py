from __future__ import annotations
from enum import Enum
from typing import Any


class DubbingLiveMaxLagS(int, Enum):
    """An enumeration representing different categories.

    :cvar _7: 7
    :vartype _7: int
    :cvar _8: 8
    :vartype _8: int
    :cvar _9: 9
    :vartype _9: int
    :cvar _10: 10
    :vartype _10: int
    :cvar _12: 12
    :vartype _12: int
    :cvar _15: 15
    :vartype _15: int
    :cvar _18: 18
    :vartype _18: int
    :cvar _20: 20
    :vartype _20: int
    :cvar _25: 25
    :vartype _25: int
    :cvar _30: 30
    :vartype _30: int
    """

    _7 = 7
    _8 = 8
    _9 = 9
    _10 = 10
    _12 = 12
    _15 = 15
    _18 = 18
    _20 = 20
    _25 = 25
    _30 = 30

    @staticmethod
    def list():
        """Lists all enum values.

        :return: A list of all enum values.
        :rtype: list
        """
        return list(map(lambda x: x.value, DubbingLiveMaxLagS._member_map_.values()))
