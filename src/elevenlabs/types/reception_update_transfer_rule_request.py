from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class ReceptionUpdateTransferRuleRequest(BaseModel):
    """Request model for updating an existing transfer rule.

    :param label: label
    :type label: str
    :param phone_number: phone_number
    :type phone_number: str
    :param condition: condition
    :type condition: str
    :param post_dial_digits: DTMF digits automatically played after the transfer destination picks up (e.g. '1' to answer a 'press 1 to accept' screen, or 'www1234' to key an extension after a pause). Valid characters are 0-9, *, #, w (0.5s pause) and W (1s pause). Twilio transfers only., defaults to None
    :type post_dial_digits: str, optional
    """

    label: str
    phone_number: str
    condition: str
    post_dial_digits: Optional[str] = Field(
        default=None,
        description="DTMF digits automatically played after the transfer destination picks up (e.g. '1' to answer a 'press 1 to accept' screen, or 'www1234' to key an extension after a pause). Valid characters are 0-9, *, #, w (0.5s pause) and W (1s pause). Twilio transfers only.",
    )
