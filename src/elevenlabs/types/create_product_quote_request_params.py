from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

CreateProductQuoteRequestParamsSmbToolType = typing.Union[
    typing.Literal["create_product_quote_request"], typing.Any
]


class CreateProductQuoteRequestParams(BaseModel):
    """CreateProductQuoteRequestParams

    :param smb_tool_type: smb_tool_type, defaults to None
    :type smb_tool_type: CreateProductQuoteRequestParamsSmbToolType, optional
    """

    smb_tool_type: Optional[CreateProductQuoteRequestParamsSmbToolType] = Field(
        default=None
    )
