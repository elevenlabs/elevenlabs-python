from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

AlertingSlackNotifierResponseType = typing.Union[
    typing.Literal["integration"], typing.Any
]

AlertingSlackNotifierResponseIntegrationType = typing.Union[
    typing.Literal["slack"], typing.Any
]


class AlertingSlackNotifierResponse(BaseModel):
    """AlertingSlackNotifierResponse

    :param type: type, defaults to None
    :type type: AlertingSlackNotifierResponseType, optional
    :param integration_type: integration_type, defaults to None
    :type integration_type: AlertingSlackNotifierResponseIntegrationType, optional
    :param connection_id: connection_id
    :type connection_id: str
    :param channel_id: channel_id
    :type channel_id: str
    """

    type: Optional[AlertingSlackNotifierResponseType] = Field(default=None)
    integration_type: Optional[AlertingSlackNotifierResponseIntegrationType] = Field(
        default=None
    )
    connection_id: str
    channel_id: str
