from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

AlertingIntegrationNotifierType = typing.Union[
    typing.Literal["integration"], typing.Any
]

AlertingIntegrationNotifierIntegrationType = typing.Union[
    typing.Literal["pagerduty", "slack"], typing.Any
]


class AlertingIntegrationNotifier(BaseModel):
    """AlertingIntegrationNotifier

    :param type: type, defaults to None
    :type type: AlertingIntegrationNotifierType, optional
    :param integration_type: Integration to deliver to. The server treats an omitted value as ``pagerduty``., defaults to None
    :type integration_type: AlertingIntegrationNotifierIntegrationType, optional
    :param connection_id: ID of the workspace integration connection to deliver alert lifecycle notifications to. The connection's integration must have the monitoring capability and match ``integration_type``.
    :type connection_id: str
    :param channel_id: ID of the Slack channel to post alert notifications to, e.g. ``C0123456789``. Required when ``integration_type`` is ``slack``. The Slack app must be a member of the channel and have the ``chat:write`` scope, or ``chat:write.public`` for public channels it has not joined., defaults to None
    :type channel_id: str, optional
    """

    type: Optional[AlertingIntegrationNotifierType] = Field(default=None)
    integration_type: Optional[AlertingIntegrationNotifierIntegrationType] = Field(
        default=None,
        description="Integration to deliver to. The server treats an omitted value as ``pagerduty``.",
    )
    connection_id: str = Field(
        description="ID of the workspace integration connection to deliver alert lifecycle notifications to. The connection's integration must have the monitoring capability and match ``integration_type``."
    )
    channel_id: Optional[str] = Field(
        default=None,
        description="ID of the Slack channel to post alert notifications to, e.g. ``C0123456789``. Required when ``integration_type`` is ``slack``. The Slack app must be a member of the channel and have the ``chat:write`` scope, or ``chat:write.public`` for public channels it has not joined.",
    )
