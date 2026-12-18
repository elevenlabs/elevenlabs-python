from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .file_content_part import FileContentPart

ClientToolResultItemType = typing.Union[
    typing.Literal["client_tool_result"], typing.Any
]

ClientToolResultItemErrorType = typing.Union[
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


class ClientToolResultItem(BaseModel):
    """A `client_tool_result` whose `type` is required, so that it can share `input` with other items.

    :param type: type
    :type type: ClientToolResultItemType
    :param tool_call_id: ID of the tool call this result corresponds to.
    :type tool_call_id: str
    :param result: result
    :type result: str
    :param is_error: is_error
    :type is_error: bool
    :param error_type: Optional category for the failure reason. When set, `is_error` is treated as true. `user_rejected` is special-cased to mark the tool as not having been called., defaults to None
    :type error_type: ClientToolResultItemErrorType, optional
    :param files: Files that the tool returned, such as images, up to 5. The agent sees them with the tool result. They do not count toward the input size limit., defaults to None
    :type files: List[FileContentPart], optional
    """

    type: ClientToolResultItemType = Field(default="client_tool_result")
    tool_call_id: str = Field(
        description="ID of the tool call this result corresponds to."
    )
    result: str
    is_error: bool
    error_type: Optional[ClientToolResultItemErrorType] = Field(
        default=None,
        description="Optional category for the failure reason. When set, `is_error` is treated as true. `user_rejected` is special-cased to mark the tool as not having been called.",
    )
    files: Optional[List[FileContentPart]] = Field(
        default=None,
        description="Files that the tool returned, such as images, up to 5. The agent sees them with the tool result. They do not count toward the input size limit.",
    )
