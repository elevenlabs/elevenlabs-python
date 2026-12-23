from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .lipsync_outputs import LipsyncOutputs
from .dubbing_error_response import DubbingErrorResponse

LipsyncResponseStatus = typing.Union[
    typing.Literal[
        "preparing", "queued", "processing", "completed", "failed", "rejected"
    ],
    typing.Any,
]


class LipsyncResponse(BaseModel):
    """LipsyncResponse

    :param lipsync_id: Unique identifier of the lipsync job.
    :type lipsync_id: str
    :param status: `preparing` while the media is fetched and prepared, `queued` while it waits for a lipsync worker, `processing` while it is lipsynced, `completed` once the lipsynced video is ready, `rejected` when the source can't be lipsynced (too long, no audio, unreadable) or the workspace hasn't enough credits for it, or `failed`.
    :type status: LipsyncResponseStatus
    :param model_id: Identifier of the lipsync model used for the job.
    :type model_id: str
    :param reference: The `reference` passed at creation, echoed verbatim., defaults to None
    :type reference: str, optional
    :param duration_s: Duration of the source video, in seconds; `null` until the video has been processed., defaults to None
    :type duration_s: float, optional
    :param outputs: Signed output URLs; `null` unless `status` is `completed`., defaults to None
    :type outputs: LipsyncOutputs, optional
    :param error: Why the job failed; `null` unless `status` is `failed` or `rejected`., defaults to None
    :type error: DubbingErrorResponse, optional
    :param created_at: When the job was created.
    :type created_at: str
    :param completed_at: When the job completed or failed; `null` while it is in progress., defaults to None
    :type completed_at: str, optional
    :param expires_at: When the job and its output are scheduled for deletion; from then on the job can no longer be fetched. `null` while it is in progress., defaults to None
    :type expires_at: str, optional
    """

    lipsync_id: str = Field(description="Unique identifier of the lipsync job.")
    status: LipsyncResponseStatus = Field(
        description="`preparing` while the media is fetched and prepared, `queued` while it waits for a lipsync worker, `processing` while it is lipsynced, `completed` once the lipsynced video is ready, `rejected` when the source can't be lipsynced (too long, no audio, unreadable) or the workspace hasn't enough credits for it, or `failed`."
    )
    model_id: str = Field(
        description="Identifier of the lipsync model used for the job."
    )
    reference: Optional[str] = Field(
        default=None, description="The `reference` passed at creation, echoed verbatim."
    )
    duration_s: Optional[float] = Field(
        default=None,
        description="Duration of the source video, in seconds; `null` until the video has been processed.",
    )
    outputs: Optional[LipsyncOutputs] = Field(
        default=None,
        description="Signed output URLs; `null` unless `status` is `completed`.",
    )
    error: Optional[DubbingErrorResponse] = Field(
        default=None,
        description="Why the job failed; `null` unless `status` is `failed` or `rejected`.",
    )
    created_at: str = Field(description="When the job was created.")
    completed_at: Optional[str] = Field(
        default=None,
        description="When the job completed or failed; `null` while it is in progress.",
    )
    expires_at: Optional[str] = Field(
        default=None,
        description="When the job and its output are scheduled for deletion; from then on the job can no longer be fetched. `null` while it is in progress.",
    )
