from __future__ import annotations
import typing
from typing import Union
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Literal
from .utils.base_model import BaseModel
from .ticket_event_visibility import TicketEventVisibility
from .ticket_priority import TicketPriority
from .ticket_event_requester_author_response import TicketEventRequesterAuthorResponse
from .ticket_event_third_party_author_response import (
    TicketEventThirdPartyAuthorResponse,
)
from .ticket_event_ai_agent_author_response import TicketEventAiAgentAuthorResponse
from .ticket_event_human_agent_author_response import (
    TicketEventHumanAgentAuthorResponse,
)


# fernMode variant type for a shared-component member of TicketPriorityChangedEventResponseAuthor
class TicketPriorityChangedEventResponseAuthor_Requester(
    TicketEventRequesterAuthorResponse
):
    type: Literal["requester"] = Field(default="requester")


# fernMode variant type for a shared-component member of TicketPriorityChangedEventResponseAuthor
class TicketPriorityChangedEventResponseAuthor_ThirdParty(
    TicketEventThirdPartyAuthorResponse
):
    type: Literal["third_party"] = Field(default="third_party")


# fernMode variant type for a shared-component member of TicketPriorityChangedEventResponseAuthor
class TicketPriorityChangedEventResponseAuthor_AiAgent(
    TicketEventAiAgentAuthorResponse
):
    type: Literal["ai_agent"] = Field(default="ai_agent")


# fernMode variant type for a shared-component member of TicketPriorityChangedEventResponseAuthor
class TicketPriorityChangedEventResponseAuthor_HumanAgent(
    TicketEventHumanAgentAuthorResponse
):
    type: Literal["human_agent"] = Field(default="human_agent")


# Union type for TicketPriorityChangedEventResponseAuthor
# Pydantic selects the member by the value of its "type" field
TicketPriorityChangedEventResponseAuthor = Annotated[
    Union[
        TicketPriorityChangedEventResponseAuthor_Requester,
        TicketPriorityChangedEventResponseAuthor_ThirdParty,
        TicketPriorityChangedEventResponseAuthor_AiAgent,
        TicketPriorityChangedEventResponseAuthor_HumanAgent,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of TicketPriorityChangedEventResponseAuthor
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

TicketPriorityChangedEventResponseAuthor_adapter: TypeAdapter[Any] = TypeAdapter(
    TicketPriorityChangedEventResponseAuthor
)


TicketPriorityChangedEventResponseType = typing.Union[
    typing.Literal["priority_changed"], typing.Any
]


class TicketPriorityChangedEventResponse(BaseModel):
    """TicketPriorityChangedEventResponse

    :param id: id
    :type id: str
    :param visibility: visibility
    :type visibility: TicketEventVisibility
    :param author: author
    :type author: TicketPriorityChangedEventResponseAuthor
    :param created_at_unix_secs: created_at_unix_secs
    :type created_at_unix_secs: int
    :param type: type
    :type type: TicketPriorityChangedEventResponseType
    :param before: before
    :type before: TicketPriority
    :param after: after
    :type after: TicketPriority
    """

    id: str
    visibility: TicketEventVisibility
    author: TicketPriorityChangedEventResponseAuthor
    created_at_unix_secs: int
    type: TicketPriorityChangedEventResponseType = Field(default="priority_changed")
    before: TicketPriority
    after: TicketPriority
