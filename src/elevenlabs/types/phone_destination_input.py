from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

PhoneDestinationInputType = typing.Union[typing.Literal["phone"], typing.Any]


class PhoneDestinationInput(BaseModel):
    """PhoneDestinationInput

    :param destination: Phone number, SIP URI, or the dynamic variable name that resolves to one.
    :type destination: str
    :param type: type, defaults to None
    :type type: PhoneDestinationInputType, optional
    """

    destination: str = Field(
        description="Phone number, SIP URI, or the dynamic variable name that resolves to one."
    )
    type: Optional[PhoneDestinationInputType] = Field(default=None)
