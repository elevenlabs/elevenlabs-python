from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class DubbingRegenerateResponse(BaseModel):
    """The accepted re-dub: what it covers and what it cost.

    :param regenerated_segment_ids: The segments this re-dub re-synthesizes: those with edits to apply and those named in `segment_ids`.
    :type regenerated_segment_ids: List[str]
    :param regenerated_seconds: Seconds of audio this re-dub covers — the edited regions only, never the whole target. `charged_seconds` is the part of it that was billed.
    :type regenerated_seconds: float
    :param charged_seconds: Seconds actually billed, after the free-regeneration allowance. Zero when the re-dub cost nothing — either the allowance covered all of it, or the project's included generation did.
    :type charged_seconds: float
    :param free_regeneration_seconds_remaining: Free-regeneration seconds left for this language target after this re-dub. The allowance is the source's own duration.
    :type free_regeneration_seconds_remaining: float
    """

    regenerated_segment_ids: List[str] = Field(
        description="The segments this re-dub re-synthesizes: those with edits to apply and those named in `segment_ids`."
    )
    regenerated_seconds: float = Field(
        description="Seconds of audio this re-dub covers — the edited regions only, never the whole target. `charged_seconds` is the part of it that was billed."
    )
    charged_seconds: float = Field(
        description="Seconds actually billed, after the free-regeneration allowance. Zero when the re-dub cost nothing — either the allowance covered all of it, or the project's included generation did."
    )
    free_regeneration_seconds_remaining: float = Field(
        description="Free-regeneration seconds left for this language target after this re-dub. The allowance is the source's own duration."
    )
