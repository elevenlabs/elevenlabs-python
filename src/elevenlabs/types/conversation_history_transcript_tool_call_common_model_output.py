from __future__ import annotations
from typing import Union
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Literal
from .utils.base_model import BaseModel
from .tool_type import ToolType
from .conversation_history_transcript_tool_call_webhook_details import (
    ConversationHistoryTranscriptToolCallWebhookDetails,
)
from .conversation_history_transcript_tool_call_client_details import (
    ConversationHistoryTranscriptToolCallClientDetails,
)
from .conversation_history_transcript_tool_call_mcp_details import (
    ConversationHistoryTranscriptToolCallMcpDetails,
)
from .conversation_history_transcript_tool_call_api_integration_webhook_details_output import (
    ConversationHistoryTranscriptToolCallApiIntegrationWebhookDetailsOutput,
)


# fernMode variant type for a shared-component member of ConversationHistoryTranscriptToolCallCommonModelOutputToolDetails
class ConversationHistoryTranscriptToolCallCommonModelOutputToolDetails_Webhook(
    ConversationHistoryTranscriptToolCallWebhookDetails
):
    type: Literal["webhook"] = Field(default="webhook")


# fernMode variant type for a shared-component member of ConversationHistoryTranscriptToolCallCommonModelOutputToolDetails
class ConversationHistoryTranscriptToolCallCommonModelOutputToolDetails_Client(
    ConversationHistoryTranscriptToolCallClientDetails
):
    type: Literal["client"] = Field(default="client")


# fernMode variant type for a shared-component member of ConversationHistoryTranscriptToolCallCommonModelOutputToolDetails
class ConversationHistoryTranscriptToolCallCommonModelOutputToolDetails_Mcp(
    ConversationHistoryTranscriptToolCallMcpDetails
):
    type: Literal["mcp"] = Field(default="mcp")


# fernMode variant type for a shared-component member of ConversationHistoryTranscriptToolCallCommonModelOutputToolDetails
class ConversationHistoryTranscriptToolCallCommonModelOutputToolDetails_ApiIntegrationWebhook(
    ConversationHistoryTranscriptToolCallApiIntegrationWebhookDetailsOutput
):
    type: Literal["api_integration_webhook"] = Field(default="api_integration_webhook")


# Union type for ConversationHistoryTranscriptToolCallCommonModelOutputToolDetails
# Pydantic selects the member by the value of its "type" field
ConversationHistoryTranscriptToolCallCommonModelOutputToolDetails = Annotated[
    Union[
        ConversationHistoryTranscriptToolCallCommonModelOutputToolDetails_Webhook,
        ConversationHistoryTranscriptToolCallCommonModelOutputToolDetails_Client,
        ConversationHistoryTranscriptToolCallCommonModelOutputToolDetails_Mcp,
        ConversationHistoryTranscriptToolCallCommonModelOutputToolDetails_ApiIntegrationWebhook,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of ConversationHistoryTranscriptToolCallCommonModelOutputToolDetails
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

ConversationHistoryTranscriptToolCallCommonModelOutputToolDetails_adapter: TypeAdapter[
    Any
] = TypeAdapter(ConversationHistoryTranscriptToolCallCommonModelOutputToolDetails)


class ConversationHistoryTranscriptToolCallCommonModelOutput(BaseModel):
    """ConversationHistoryTranscriptToolCallCommonModelOutput

    :param type: type, defaults to None
    :type type: ToolType, optional
    :param request_id: request_id
    :type request_id: str
    :param tool_name: tool_name
    :type tool_name: str
    :param tool_id: ID of the called tool. Not set for tools without an ID, such as system tools., defaults to None
    :type tool_id: str, optional
    :param params_as_json: params_as_json
    :type params_as_json: str
    :param tool_has_been_called: tool_has_been_called
    :type tool_has_been_called: bool
    :param tool_details: tool_details, defaults to None
    :type tool_details: ConversationHistoryTranscriptToolCallCommonModelOutputToolDetails, optional
    """

    type: Optional[ToolType] = Field(default=None)
    request_id: str
    tool_name: str
    tool_id: Optional[str] = Field(
        default=None,
        description="ID of the called tool. Not set for tools without an ID, such as system tools.",
    )
    params_as_json: str
    tool_has_been_called: bool
    tool_details: Optional[
        ConversationHistoryTranscriptToolCallCommonModelOutputToolDetails
    ] = Field(default=None)
