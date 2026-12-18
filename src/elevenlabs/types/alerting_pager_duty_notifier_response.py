from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

AlertingPagerDutyNotifierResponseType = typing.Union[
    typing.Literal["integration"], typing.Any
]

AlertingPagerDutyNotifierResponseIntegrationType = typing.Union[
    typing.Literal["pagerduty"], typing.Any
]


class AlertingPagerDutyNotifierResponse(BaseModel):
    """AlertingPagerDutyNotifierResponse

    :param type: type, defaults to None
    :type type: AlertingPagerDutyNotifierResponseType, optional
    :param integration_type: integration_type, defaults to None
    :type integration_type: AlertingPagerDutyNotifierResponseIntegrationType, optional
    :param connection_id: connection_id
    :type connection_id: str
    """

    type: Optional[AlertingPagerDutyNotifierResponseType] = Field(default=None)
    integration_type: Optional[AlertingPagerDutyNotifierResponseIntegrationType] = (
        Field(default=None)
    )
    connection_id: str
