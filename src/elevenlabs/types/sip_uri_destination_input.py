from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

SipUriDestinationInputType = typing.Union[typing.Literal["sip_uri"], typing.Any]


class SipUriDestinationInput(BaseModel):
    """SipUriDestinationInput

    :param destination: Phone number, SIP URI, or the dynamic variable name that resolves to one.
    :type destination: str
    :param type: type, defaults to None
    :type type: SipUriDestinationInputType, optional
    """

    destination: str = Field(
        description="Phone number, SIP URI, or the dynamic variable name that resolves to one."
    )
    type: Optional[SipUriDestinationInputType] = Field(default=None)
