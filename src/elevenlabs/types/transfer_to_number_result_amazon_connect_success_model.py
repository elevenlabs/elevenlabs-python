from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel

TransferToNumberResultAmazonConnectSuccessModelResultType = typing.Union[
    typing.Literal["transfer_to_number_amazon_connect_success"], typing.Any
]

TransferToNumberResultAmazonConnectSuccessModelStatus = typing.Union[
    typing.Literal["success"], typing.Any
]


class TransferToNumberResultAmazonConnectSuccessModel(BaseModel):
    """TransferToNumberResultAmazonConnectSuccessModel

    :param result_type: result_type, defaults to None
    :type result_type: TransferToNumberResultAmazonConnectSuccessModelResultType, optional
    :param status: status, defaults to None
    :type status: TransferToNumberResultAmazonConnectSuccessModelStatus, optional
    :param reason: Why the agent escalated, as sent to Amazon Connect with the Escalate outcome., defaults to None
    :type reason: str, optional
    :param client_message: Message spoken to the caller before the session was handed back to Amazon Connect., defaults to None
    :type client_message: str, optional
    :param note: Set when the agent echoed an invalid option and the only configured one was used., defaults to None
    :type note: str, optional
    """

    result_type: Optional[TransferToNumberResultAmazonConnectSuccessModelResultType] = (
        Field(default=None)
    )
    status: Optional[TransferToNumberResultAmazonConnectSuccessModelStatus] = Field(
        default=None
    )
    reason: Optional[str] = Field(
        default=None,
        description="Why the agent escalated, as sent to Amazon Connect with the Escalate outcome.",
    )
    client_message: Optional[str] = Field(
        default=None,
        description="Message spoken to the caller before the session was handed back to Amazon Connect.",
    )
    note: Optional[str] = Field(
        default=None,
        description="Set when the agent echoed an invalid option and the only configured one was used.",
    )
