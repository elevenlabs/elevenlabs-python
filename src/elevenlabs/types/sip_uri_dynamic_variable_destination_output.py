from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

SipUriDynamicVariableDestinationOutputType = typing.Union[
    typing.Literal["sip_uri_dynamic_variable"], typing.Any
]


class SipUriDynamicVariableDestinationOutput(BaseModel):
    """SipUriDynamicVariableDestinationOutput

    :param destination: Phone number, SIP URI, or the dynamic variable name that resolves to one.
    :type destination: str
    :param type: type
    :type type: SipUriDynamicVariableDestinationOutputType
    """

    destination: str = Field(
        description="Phone number, SIP URI, or the dynamic variable name that resolves to one."
    )
    type: SipUriDynamicVariableDestinationOutputType = Field(
        default="sip_uri_dynamic_variable"
    )
