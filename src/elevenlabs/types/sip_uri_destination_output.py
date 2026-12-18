from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

SipUriDestinationOutputType = typing.Union[typing.Literal["sip_uri"], typing.Any]


class SipUriDestinationOutput(BaseModel):
    """SipUriDestinationOutput

    :param destination: Phone number, SIP URI, or the dynamic variable name that resolves to one.
    :type destination: str
    :param type: type
    :type type: SipUriDestinationOutputType
    """

    destination: str = Field(
        description="Phone number, SIP URI, or the dynamic variable name that resolves to one."
    )
    type: SipUriDestinationOutputType = Field(default="sip_uri")
