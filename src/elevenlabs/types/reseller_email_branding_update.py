from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel

ResellerEmailBrandingUpdateLanguage = typing.Union[
    typing.Literal["en", "pt-br"], typing.Any
]


class ResellerEmailBrandingUpdate(BaseModel):
    """The email branding fields, each checked alone; the PUT merges them over the stored ones.

    :param brand_color: brand_color, defaults to None
    :type brand_color: str, optional
    :param button_text_color: button_text_color, defaults to None
    :type button_text_color: str, optional
    :param language: language, defaults to None
    :type language: ResellerEmailBrandingUpdateLanguage, optional
    """

    brand_color: Optional[str] = Field(default=None)
    button_text_color: Optional[str] = Field(default=None)
    language: Optional[ResellerEmailBrandingUpdateLanguage] = Field(default=None)
