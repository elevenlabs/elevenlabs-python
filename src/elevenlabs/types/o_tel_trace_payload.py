from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .o_tel_resource_spans import OTelResourceSpans


class OTelTracePayload(BaseModel):
    """OTelTracePayload

    :param resource_spans: resource_spans
    :type resource_spans: List[OTelResourceSpans]
    """

    resource_spans: List[OTelResourceSpans] = Field(
        validation_alias="resourceSpans", serialization_alias="resourceSpans"
    )
