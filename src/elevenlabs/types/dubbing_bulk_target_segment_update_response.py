from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .dubbing_target_transcript_segment import DubbingTargetTranscriptSegment


class DubbingBulkTargetSegmentUpdateResponse(BaseModel):
    """The result of a bulk target edit: the updated segments and the new revision.

    :param segments: The edited target segments in their updated state.
    :type segments: List[DubbingTargetTranscriptSegment]
    :param revision: The target's revision after the edits.
    :type revision: int
    """

    segments: List[DubbingTargetTranscriptSegment] = Field(
        description="The edited target segments in their updated state."
    )
    revision: int = Field(description="The target's revision after the edits.")
