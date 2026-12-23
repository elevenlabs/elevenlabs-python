from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

AlertingPagerDutyNotifierType = typing.Union[typing.Literal["integration"], typing.Any]

AlertingPagerDutyNotifierIntegrationType = typing.Union[
    typing.Literal["pagerduty"], typing.Any
]


class AlertingPagerDutyNotifier(BaseModel):
    """AlertingPagerDutyNotifier

    :param type: type, defaults to None
    :type type: AlertingPagerDutyNotifierType, optional
    :param integration_type: integration_type, defaults to None
    :type integration_type: AlertingPagerDutyNotifierIntegrationType, optional
    :param connection_id: ID of the workspace integration connection to deliver alert lifecycle notifications to. The connection's integration must have the monitoring capability and match ``integration_type``.
    :type connection_id: str
    """

    type: Optional[AlertingPagerDutyNotifierType] = Field(default=None)
    integration_type: Optional[AlertingPagerDutyNotifierIntegrationType] = Field(
        default=None
    )
    connection_id: str = Field(
        description="ID of the workspace integration connection to deliver alert lifecycle notifications to. The connection's integration must have the monitoring capability and match ``integration_type``."
    )
