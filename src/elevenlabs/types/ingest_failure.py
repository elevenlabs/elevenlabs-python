from __future__ import annotations
import typing
from typing import Any

IngestFailure = typing.Union[
    typing.Literal[
        "blocked_url",
        "dns_failure",
        "host_unreachable",
        "access_refused",
        "crawl_timeout",
        "no_pages",
        "no_content",
        "upstream_timeout",
        "upstream_error",
        "unknown",
    ],
    typing.Any,
]
