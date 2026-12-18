from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

PhoneDestinationOutputType = typing.Union[typing.Literal["phone"], typing.Any]


class PhoneDestinationOutput(BaseModel):
    """PhoneDestinationOutput

    :param destination: Phone number, SIP URI, or the dynamic variable name that resolves to one.
    :type destination: str
    :param type: type
    :type type: PhoneDestinationOutputType
    """

    destination: str = Field(
        description="Phone number, SIP URI, or the dynamic variable name that resolves to one."
    )
    type: PhoneDestinationOutputType = Field(default="phone")
