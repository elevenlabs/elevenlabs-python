from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class ReceptionTransferRule(BaseModel):
    """A configured phone number that the agent can transfer calls to.

    :param label: label
    :type label: str
    :param phone_number: phone_number
    :type phone_number: str
    :param condition: condition
    :type condition: str
    :param post_dial_digits: DTMF digits automatically played after the transfer destination picks up (e.g. '1' to answer a 'press 1 to accept' screen, or 'www1234' to key an extension after a pause). Valid characters are 0-9, *, #, w (0.5s pause) and W (1s pause). Twilio transfers only., defaults to None
    :type post_dial_digits: str, optional
    :param id: ID of the transfer rule., defaults to None
    :type id: str, optional
    :param created_at_unix: Unix timestamp (seconds since epoch), defaults to None
    :type created_at_unix: int, optional
    :param updated_at_unix: When the transfer rule was last edited, as a Unix timestamp in seconds; unset until its first edit., defaults to None
    :type updated_at_unix: int, optional
    """

    label: str
    phone_number: str
    condition: str
    post_dial_digits: Optional[str] = Field(
        default=None,
        description="DTMF digits automatically played after the transfer destination picks up (e.g. '1' to answer a 'press 1 to accept' screen, or 'www1234' to key an extension after a pause). Valid characters are 0-9, *, #, w (0.5s pause) and W (1s pause). Twilio transfers only.",
    )
    id: Optional[str] = Field(default=None, description="ID of the transfer rule.")
    created_at_unix: Optional[int] = Field(
        default=None, description="Unix timestamp (seconds since epoch)"
    )
    updated_at_unix: Optional[int] = Field(
        default=None,
        description="When the transfer rule was last edited, as a Unix timestamp in seconds; unset until its first edit.",
    )
