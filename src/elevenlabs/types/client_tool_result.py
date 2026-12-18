from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

ClientToolResultType = typing.Union[typing.Literal["client_tool_result"], typing.Any]

ClientToolResultErrorType = typing.Union[
    typing.Literal[
        "user_rejected",
        "external_server",
        "external_client",
        "customer_auth",
        "client_timeout",
        "unknown",
    ],
    typing.Any,
]


class ClientToolResult(BaseModel):
    """ClientToolResult

    :param type: type, defaults to None
    :type type: ClientToolResultType, optional
    :param tool_call_id: ID of the tool call this result corresponds to.
    :type tool_call_id: str
    :param result: result
    :type result: str
    :param is_error: is_error
    :type is_error: bool
    :param error_type: Optional category for the failure reason. When set, `is_error` is treated as true. `user_rejected` is special-cased to mark the tool as not having been called., defaults to None
    :type error_type: ClientToolResultErrorType, optional
    """

    type: Optional[ClientToolResultType] = Field(default=None)
    tool_call_id: str = Field(
        description="ID of the tool call this result corresponds to."
    )
    result: str
    is_error: bool
    error_type: Optional[ClientToolResultErrorType] = Field(
        default=None,
        description="Optional category for the failure reason. When set, `is_error` is treated as true. `user_rejected` is special-cased to mark the tool as not having been called.",
    )
