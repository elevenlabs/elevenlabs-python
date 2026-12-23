from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .phone_number_transfer import PhoneNumberTransfer
from .transfer_rule_output import TransferRuleOutput

TransferToNumberToolConfigOutputSystemToolType = typing.Union[
    typing.Literal["transfer_to_number"], typing.Any
]


class TransferToNumberToolConfigOutput(BaseModel):
    """TransferToNumberToolConfigOutput

    :param system_tool_type: system_tool_type, defaults to None
    :type system_tool_type: TransferToNumberToolConfigOutputSystemToolType, optional
    :param transfers: transfers
    :type transfers: List[PhoneNumberTransfer]
    :param transfer_rules: Per-provider transfer configuration. Mutually exclusive with `transfers`: a tool sets exactly one of the two. When present, the configuration matching the call's telephony provider is offered to the agent and executed., defaults to None
    :type transfer_rules: List[TransferRuleOutput], optional
    :param enable_client_message: Whether to play a message to the client while they wait for transfer. Defaults to true for backward compatibility., defaults to None
    :type enable_client_message: bool, optional
    """

    system_tool_type: Optional[TransferToNumberToolConfigOutputSystemToolType] = Field(
        default=None
    )
    transfers: List[PhoneNumberTransfer]
    transfer_rules: Optional[List[TransferRuleOutput]] = Field(
        default=None,
        description="Per-provider transfer configuration. Mutually exclusive with `transfers`: a tool sets exactly one of the two. When present, the configuration matching the call's telephony provider is offered to the agent and executed.",
    )
    enable_client_message: Optional[bool] = Field(
        default=None,
        description="Whether to play a message to the client while they wait for transfer. Defaults to true for backward compatibility.",
    )
