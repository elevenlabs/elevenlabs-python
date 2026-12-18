from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

PhoneDynamicVariableDestinationOutputType = typing.Union[
    typing.Literal["phone_dynamic_variable"], typing.Any
]


class PhoneDynamicVariableDestinationOutput(BaseModel):
    """PhoneDynamicVariableDestinationOutput

    :param destination: Phone number, SIP URI, or the dynamic variable name that resolves to one.
    :type destination: str
    :param type: type
    :type type: PhoneDynamicVariableDestinationOutputType
    """

    destination: str = Field(
        description="Phone number, SIP URI, or the dynamic variable name that resolves to one."
    )
    type: PhoneDynamicVariableDestinationOutputType = Field(
        default="phone_dynamic_variable"
    )
