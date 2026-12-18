from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class BodyCheckWatermarkV1ContentProvenanceWatermarkPost(BaseModel):
    """BodyCheckWatermarkV1ContentProvenanceWatermarkPost

    :param file: Audio file to check for an embedded watermark.
    :type file: bytes
    :param version: Watermark decoder version. Defaults to latest., defaults to None
    :type version: str, optional
    """

    file: bytes = Field(description="Audio file to check for an embedded watermark.")
    version: Optional[str] = Field(
        default=None, description="Watermark decoder version. Defaults to latest."
    )
