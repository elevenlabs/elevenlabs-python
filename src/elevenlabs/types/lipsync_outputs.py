from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class LipsyncOutputs(BaseModel):
    """Signed, time-limited download URLs for a lipsync job's outputs.

    :param synced_video: Signed URL for the lipsynced video, in MP4. The link is valid for at least one hour after it is issued; re-read the job for a fresh one., defaults to None
    :type synced_video: str, optional
    """

    synced_video: Optional[str] = Field(
        default=None,
        description="Signed URL for the lipsynced video, in MP4. The link is valid for at least one hour after it is issued; re-read the job for a fresh one.",
    )
