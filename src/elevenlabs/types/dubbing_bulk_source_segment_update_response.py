from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .dubbing_transcript_segment import DubbingTranscriptSegment


class DubbingBulkSourceSegmentUpdateResponse(BaseModel):
    """The result of a bulk source edit: the updated segments and the new revision.

    :param segments: The edited segments in their updated state.
    :type segments: List[DubbingTranscriptSegment]
    :param revision: The project's source-transcript revision after the edits.
    :type revision: int
    """

    segments: List[DubbingTranscriptSegment] = Field(
        description="The edited segments in their updated state."
    )
    revision: int = Field(
        description="The project's source-transcript revision after the edits."
    )
