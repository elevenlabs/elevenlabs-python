from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from typing import Dict
from .utils.base_model import BaseModel
from .dubbing_target_segment_update_request import DubbingTargetSegmentUpdateRequest


class DubbingBulkTargetSegmentUpdateRequest(BaseModel):
    """Edit several target translations at once, applied atomically (all succeed or none do).

    :param segments: Map of segment ID to the translation edit to apply to that segment. At least one entry and at most 500.
    :type segments: Dict[str, DubbingTargetSegmentUpdateRequest]
    """

    segments: Dict[str, DubbingTargetSegmentUpdateRequest] = Field(
        description="Map of segment ID to the translation edit to apply to that segment. At least one entry and at most 500."
    )
