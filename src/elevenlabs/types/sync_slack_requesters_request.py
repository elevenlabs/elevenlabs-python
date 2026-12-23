from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class SyncSlackRequestersRequest(BaseModel):
    """SyncSlackRequestersRequest

    :param integration_connection_id: integration_connection_id
    :type integration_connection_id: str
    """

    integration_connection_id: str
