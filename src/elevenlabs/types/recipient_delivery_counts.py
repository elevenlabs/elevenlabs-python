from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class RecipientDeliveryCounts(BaseModel):
    """RecipientDeliveryCounts

    :param sent: sent, defaults to None
    :type sent: int, optional
    :param delivered: delivered, defaults to None
    :type delivered: int, optional
    :param read: read, defaults to None
    :type read: int, optional
    :param replied: replied, defaults to None
    :type replied: int, optional
    :param failed: failed, defaults to None
    :type failed: int, optional
    """

    sent: Optional[int] = Field(default=None)
    delivered: Optional[int] = Field(default=None)
    read: Optional[int] = Field(default=None)
    replied: Optional[int] = Field(default=None)
    failed: Optional[int] = Field(default=None)
