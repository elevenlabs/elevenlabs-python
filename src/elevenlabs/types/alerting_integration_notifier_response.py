from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

AlertingIntegrationNotifierResponseType = typing.Union[
    typing.Literal["integration"], typing.Any
]

AlertingIntegrationNotifierResponseIntegrationType = typing.Union[
    typing.Literal["pagerduty", "slack"], typing.Any
]


class AlertingIntegrationNotifierResponse(BaseModel):
    """AlertingIntegrationNotifierResponse

    :param type: type, defaults to None
    :type type: AlertingIntegrationNotifierResponseType, optional
    :param integration_type: integration_type, defaults to None
    :type integration_type: AlertingIntegrationNotifierResponseIntegrationType, optional
    :param connection_id: connection_id
    :type connection_id: str
    :param channel_id: channel_id, defaults to None
    :type channel_id: str, optional
    """

    type: Optional[AlertingIntegrationNotifierResponseType] = Field(default=None)
    integration_type: Optional[AlertingIntegrationNotifierResponseIntegrationType] = (
        Field(default=None)
    )
    connection_id: str
    channel_id: Optional[str] = Field(default=None)
