from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class AlertingWebhookSecretHeaderValue(BaseModel):
    """A custom webhook header value, encrypted at rest.

    :param encrypted_value: encrypted_value
    :type encrypted_value: str
    :param nonce: nonce
    :type nonce: str
    """

    encrypted_value: str
    nonce: str
