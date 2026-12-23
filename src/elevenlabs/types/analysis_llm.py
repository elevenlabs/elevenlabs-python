from __future__ import annotations
import typing
from typing import Any

AnalysisLlm = typing.Union[
    typing.Literal[
        "gpt-5",
        "gpt-5.1",
        "gpt-5.2",
        "gpt-5.4-mini",
        "gpt-5.4-nano",
        "gpt-5.6-terra",
        "gpt-5.6-luna",
        "gpt-6-luna",
        "gpt-6.1-terra",
        "gpt-5-mini",
        "gpt-5-nano",
        "gemini-2.5-flash-lite",
        "gemini-2.5-flash",
        "gemini-3-pro-preview",
        "gemini-3-flash-preview",
        "gemini-3.1-pro-preview",
        "gemini-3.1-flash-lite-preview",
        "gemini-3.1-flash-lite",
        "gemini-3.5-flash",
        "gemini-3.6-flash",
        "gemini-3.7-flash",
        "gemini-3.8-flash",
        "claude-sonnet-4-5",
        "claude-sonnet-4-6",
        "claude-sonnet-5-5",
        "claude-haiku-5-5",
        "deepseek-v41-flash",
    ],
    typing.Any,
]
