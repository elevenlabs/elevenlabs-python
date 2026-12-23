from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

PhoneDynamicVariableDestinationInputType = typing.Union[
    typing.Literal["phone_dynamic_variable"], typing.Any
]


class PhoneDynamicVariableDestinationInput(BaseModel):
    """PhoneDynamicVariableDestinationInput

    :param destination: Phone number, SIP URI, or the dynamic variable name that resolves to one.
    :type destination: str
    :param type: type, defaults to None
    :type type: PhoneDynamicVariableDestinationInputType, optional
    """

    destination: str = Field(
        description="Phone number, SIP URI, or the dynamic variable name that resolves to one."
    )
    type: Optional[PhoneDynamicVariableDestinationInputType] = Field(default=None)
