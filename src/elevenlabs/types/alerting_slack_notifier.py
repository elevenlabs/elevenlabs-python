from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

AlertingSlackNotifierType = typing.Union[typing.Literal["integration"], typing.Any]

AlertingSlackNotifierIntegrationType = typing.Union[typing.Literal["slack"], typing.Any]


class AlertingSlackNotifier(BaseModel):
    """AlertingSlackNotifier

    :param type: type, defaults to None
    :type type: AlertingSlackNotifierType, optional
    :param integration_type: integration_type, defaults to None
    :type integration_type: AlertingSlackNotifierIntegrationType, optional
    :param connection_id: ID of the workspace integration connection to deliver alert lifecycle notifications to. The connection's integration must have the monitoring capability and match ``integration_type``.
    :type connection_id: str
    :param channel_id: ID of the Slack channel to post alert notifications to, e.g. ``C0123456789``. The Slack app must be a member of the channel and have the ``chat:write`` scope, or ``chat:write.public`` for public channels it has not joined.
    :type channel_id: str
    """

    type: Optional[AlertingSlackNotifierType] = Field(default=None)
    integration_type: Optional[AlertingSlackNotifierIntegrationType] = Field(
        default=None
    )
    connection_id: str = Field(
        description="ID of the workspace integration connection to deliver alert lifecycle notifications to. The connection's integration must have the monitoring capability and match ``integration_type``."
    )
    channel_id: str = Field(
        description="ID of the Slack channel to post alert notifications to, e.g. ``C0123456789``. The Slack app must be a member of the channel and have the ``chat:write`` scope, or ``chat:write.public`` for public channels it has not joined."
    )
