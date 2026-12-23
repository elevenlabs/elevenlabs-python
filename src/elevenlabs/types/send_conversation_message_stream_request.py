from __future__ import annotations
from typing import Union
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Literal
from .utils.base_model import BaseModel
from .user_message_input_item import UserMessageInputItem
from .client_tool_result_item import ClientToolResultItem
from .contextual_update_input_item import ContextualUpdateInputItem


# fernMode variant type for a shared-component member of SendConversationMessageStreamRequestInputItem
class SendConversationMessageStreamRequestInputItem_UserMessage(UserMessageInputItem):
    type: Literal["user_message"] = Field(default="user_message")


# fernMode variant type for a shared-component member of SendConversationMessageStreamRequestInputItem
class SendConversationMessageStreamRequestInputItem_ClientToolResult(
    ClientToolResultItem
):
    type: Literal["client_tool_result"] = Field(default="client_tool_result")


# fernMode variant type for a shared-component member of SendConversationMessageStreamRequestInputItem
class SendConversationMessageStreamRequestInputItem_ContextualUpdate(
    ContextualUpdateInputItem
):
    type: Literal["contextual_update"] = Field(default="contextual_update")


# Union type for SendConversationMessageStreamRequestInputItem
# Pydantic selects the member by the value of its "type" field
SendConversationMessageStreamRequestInputItem = Annotated[
    Union[
        SendConversationMessageStreamRequestInputItem_UserMessage,
        SendConversationMessageStreamRequestInputItem_ClientToolResult,
        SendConversationMessageStreamRequestInputItem_ContextualUpdate,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of SendConversationMessageStreamRequestInputItem
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

SendConversationMessageStreamRequestInputItem_adapter: TypeAdapter[Any] = TypeAdapter(
    SendConversationMessageStreamRequestInputItem
)


class SendConversationMessageStreamRequest(BaseModel):
    """SendConversationMessageStreamRequest

    :param input: Either one `user_message`, which starts a new turn, or `client_tool_result` items, which answer the `required_actions` of the waiting turn and continue it. Calls that they leave out stay pending. Client tools wait with no timeout. While calls are pending, a `user_message` is rejected. A `user_message` can come with `contextual_update` items, at most one per `context_id`. `client_tool_result` items that answer every pending call can come with `end` updates.
    :type input: List[SendConversationMessageStreamRequestInputItem]
    """

    input: List[SendConversationMessageStreamRequestInputItem] = Field(
        description="Either one `user_message`, which starts a new turn, or `client_tool_result` items, which answer the `required_actions` of the waiting turn and continue it. Calls that they leave out stay pending. Client tools wait with no timeout. While calls are pending, a `user_message` is rejected. A `user_message` can come with `contextual_update` items, at most one per `context_id`. `client_tool_result` items that answer every pending call can come with `end` updates."
    )
