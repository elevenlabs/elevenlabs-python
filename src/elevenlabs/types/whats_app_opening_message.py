from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class WhatsAppOpeningMessage(BaseModel):
    """The template a business-initiated conversation opened with, and how far it got.

    :param template_name: template_name
    :type template_name: str
    :param wamid: wamid, defaults to None
    :type wamid: str, optional
    :param sent_at_unix: sent_at_unix
    :type sent_at_unix: int
    :param delivered_at_unix: delivered_at_unix, defaults to None
    :type delivered_at_unix: int, optional
    :param read_at_unix: read_at_unix, defaults to None
    :type read_at_unix: int, optional
    :param replied_at_unix: replied_at_unix, defaults to None
    :type replied_at_unix: int, optional
    :param failed_at_unix: failed_at_unix, defaults to None
    :type failed_at_unix: int, optional
    :param error_code: error_code, defaults to None
    :type error_code: str, optional
    :param pricing_category: pricing_category, defaults to None
    :type pricing_category: str, optional
    :param billable: billable, defaults to None
    :type billable: bool, optional
    """

    template_name: str
    wamid: Optional[str] = Field(default=None)
    sent_at_unix: int
    delivered_at_unix: Optional[int] = Field(default=None)
    read_at_unix: Optional[int] = Field(default=None)
    replied_at_unix: Optional[int] = Field(default=None)
    failed_at_unix: Optional[int] = Field(default=None)
    error_code: Optional[str] = Field(default=None)
    pricing_category: Optional[str] = Field(default=None)
    billable: Optional[bool] = Field(default=None)
