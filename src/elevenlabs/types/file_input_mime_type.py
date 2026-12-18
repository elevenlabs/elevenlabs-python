from __future__ import annotations
import typing
from typing import Any

FileInputMimeType = typing.Union[
    typing.Literal[
        "image/png",
        "image/jpeg",
        "image/gif",
        "image/webp",
        "application/pdf",
        "text/plain",
    ],
    typing.Any,
]
