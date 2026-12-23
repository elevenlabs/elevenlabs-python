from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .permitted_phone_number_transfer import PermittedPhoneNumberTransfer
from .permitted_transfer_rule import PermittedTransferRule

PermittedTransferToNumberToolConfigSystemToolType = typing.Union[
    typing.Literal["transfer_to_number"], typing.Any
]


class PermittedTransferToNumberToolConfig(BaseModel):
    """PermittedTransferToNumberToolConfig

    :param system_tool_type: system_tool_type, defaults to None
    :type system_tool_type: PermittedTransferToNumberToolConfigSystemToolType, optional
    :param transfers: transfers
    :type transfers: List[PermittedPhoneNumberTransfer]
    :param transfer_rules: Per-provider transfer configuration. Mutually exclusive with `transfers`: a tool sets exactly one of the two. When present, the configuration matching the call's telephony provider is offered to the agent and executed., defaults to None
    :type transfer_rules: List[PermittedTransferRule], optional
    :param enable_client_message: Whether to play a message to the client while they wait for transfer. Defaults to true for backward compatibility., defaults to None
    :type enable_client_message: bool, optional
    """

    system_tool_type: Optional[PermittedTransferToNumberToolConfigSystemToolType] = (
        Field(default=None)
    )
    transfers: List[PermittedPhoneNumberTransfer]
    transfer_rules: Optional[List[PermittedTransferRule]] = Field(
        default=None,
        description="Per-provider transfer configuration. Mutually exclusive with `transfers`: a tool sets exactly one of the two. When present, the configuration matching the call's telephony provider is offered to the agent and executed.",
    )
    enable_client_message: Optional[bool] = Field(
        default=None,
        description="Whether to play a message to the client while they wait for transfer. Defaults to true for backward compatibility.",
    )
