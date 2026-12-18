from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .watermark_details import WatermarkDetails


class WatermarkCheck(BaseModel):
    """WatermarkCheck

    :param is_detected: True when an ElevenLabs watermark was found.
    :type is_detected: bool
    :param details: Matched generation record. Null when none matched.
    :type details: WatermarkDetails
    """

    is_detected: bool = Field(
        description="True when an ElevenLabs watermark was found."
    )
    details: Optional[WatermarkDetails] = Field(
        description="Matched generation record. Null when none matched."
    )
