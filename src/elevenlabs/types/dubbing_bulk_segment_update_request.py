from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from typing import Dict
from .utils.base_model import BaseModel
from .dubbing_segment_update_request import DubbingSegmentUpdateRequest


class DubbingBulkSegmentUpdateRequest(BaseModel):
    """Edit several source segments at once, applied atomically (all succeed or none do).

    :param segments: Map of segment ID to the partial update to apply to that segment. At least one entry and at most 500.
    :type segments: Dict[str, DubbingSegmentUpdateRequest]
    """

    segments: Dict[str, DubbingSegmentUpdateRequest] = Field(
        description="Map of segment ID to the partial update to apply to that segment. At least one entry and at most 500."
    )
