from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .o_tel_attribute import OTelAttribute
from .o_tel_status import OTelStatus


class OTelSpan(BaseModel):
    """OTelSpan

    :param trace_id: trace_id
    :type trace_id: str
    :param span_id: span_id
    :type span_id: str
    :param parent_span_id: parent_span_id, defaults to None
    :type parent_span_id: str, optional
    :param name: name
    :type name: str
    :param kind: kind
    :type kind: int
    :param start_time_unix_nano: start_time_unix_nano
    :type start_time_unix_nano: str
    :param end_time_unix_nano: end_time_unix_nano
    :type end_time_unix_nano: str
    :param attributes: attributes
    :type attributes: List[OTelAttribute]
    :param status: status
    :type status: OTelStatus
    """

    trace_id: str = Field(validation_alias="traceId", serialization_alias="traceId")
    span_id: str = Field(validation_alias="spanId", serialization_alias="spanId")
    parent_span_id: Optional[str] = Field(
        validation_alias="parentSpanId",
        serialization_alias="parentSpanId",
        default=None,
    )
    name: str
    kind: int
    start_time_unix_nano: str = Field(
        validation_alias="startTimeUnixNano", serialization_alias="startTimeUnixNano"
    )
    end_time_unix_nano: str = Field(
        validation_alias="endTimeUnixNano", serialization_alias="endTimeUnixNano"
    )
    attributes: List[OTelAttribute]
    status: OTelStatus
