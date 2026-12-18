from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

InitAckType = typing.Union[typing.Literal["init_ack"], typing.Any]

InitAckAuthScheme = typing.Union[
    typing.Literal["ml-dsa-44", "hs256", "none"], typing.Any
]


class InitAck(BaseModel):
    """InitAck

    :param type: type
    :type type: InitAckType
    :param auth_scheme: Authentication scheme the Speech Engine server used to verify the inbound WebSocket upgrade ('ml-dsa-44', 'hs256', or 'none').
    :type auth_scheme: InitAckAuthScheme
    :param sdk_name: Optional name of the SDK or integration hosting the Speech Engine server., defaults to None
    :type sdk_name: str, optional
    :param sdk_version: Optional version of the SDK hosting the Speech Engine server., defaults to None
    :type sdk_version: str, optional
    """

    type: InitAckType = Field(default="init_ack")
    auth_scheme: InitAckAuthScheme = Field(
        description="Authentication scheme the Speech Engine server used to verify the inbound WebSocket upgrade ('ml-dsa-44', 'hs256', or 'none')."
    )
    sdk_name: Optional[str] = Field(
        default=None,
        description="Optional name of the SDK or integration hosting the Speech Engine server.",
    )
    sdk_version: Optional[str] = Field(
        default=None,
        description="Optional version of the SDK hosting the Speech Engine server.",
    )
