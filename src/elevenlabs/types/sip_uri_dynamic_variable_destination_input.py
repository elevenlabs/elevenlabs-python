from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

SipUriDynamicVariableDestinationInputType = typing.Union[
    typing.Literal["sip_uri_dynamic_variable"], typing.Any
]


class SipUriDynamicVariableDestinationInput(BaseModel):
    """SipUriDynamicVariableDestinationInput

    :param destination: Phone number, SIP URI, or the dynamic variable name that resolves to one.
    :type destination: str
    :param type: type, defaults to None
    :type type: SipUriDynamicVariableDestinationInputType, optional
    """

    destination: str = Field(
        description="Phone number, SIP URI, or the dynamic variable name that resolves to one."
    )
    type: Optional[SipUriDynamicVariableDestinationInputType] = Field(default=None)
