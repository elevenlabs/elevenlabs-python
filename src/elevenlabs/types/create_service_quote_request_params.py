from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

CreateServiceQuoteRequestParamsSmbToolType = typing.Union[
    typing.Literal["create_service_quote_request"], typing.Any
]


class CreateServiceQuoteRequestParams(BaseModel):
    """CreateServiceQuoteRequestParams

    :param smb_tool_type: smb_tool_type, defaults to None
    :type smb_tool_type: CreateServiceQuoteRequestParamsSmbToolType, optional
    """

    smb_tool_type: Optional[CreateServiceQuoteRequestParamsSmbToolType] = Field(
        default=None
    )
