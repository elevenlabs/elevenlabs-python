from __future__ import annotations
import typing
from typing import Any

LlmChargeType = typing.Union[
    typing.Literal[
        "llm_input_tokens",
        "llm_output_tokens",
        "llm_input_cache_read_tokens",
        "llm_input_cache_write_tokens",
    ],
    typing.Any,
]
