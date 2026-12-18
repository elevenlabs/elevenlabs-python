from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class WhatsAppRecipient(BaseModel):
    """A WhatsApp user by phone number and/or BSUID; the phone wins where one is needed.

    :param phone: phone, defaults to None
    :type phone: str, optional
    :param bsuid: bsuid, defaults to None
    :type bsuid: str, optional
    """

    phone: Optional[str] = Field(default=None)
    bsuid: Optional[str] = Field(default=None)
