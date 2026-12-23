from __future__ import annotations
import typing
from typing import Any

ExternalSyncProvider = typing.Union[
    typing.Literal["google_drive", "sharepoint"], typing.Any
]
