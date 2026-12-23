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
from .ticket_status import TicketStatus
from .ticket_event_requester_author_response import TicketEventRequesterAuthorResponse
from .ticket_event_third_party_author_response import (
    TicketEventThirdPartyAuthorResponse,
)
from .ticket_event_ai_agent_author_response import TicketEventAiAgentAuthorResponse
from .ticket_event_human_agent_author_response import (
    TicketEventHumanAgentAuthorResponse,
)


# fernMode variant type for a shared-component member of TicketStatusChangedEventResponseAuthor
class TicketStatusChangedEventResponseAuthor_Requester(
    TicketEventRequesterAuthorResponse
):
    type: Literal["requester"] = Field(default="requester")


# fernMode variant type for a shared-component member of TicketStatusChangedEventResponseAuthor
class TicketStatusChangedEventResponseAuthor_ThirdParty(
    TicketEventThirdPartyAuthorResponse
):
    type: Literal["third_party"] = Field(default="third_party")


# fernMode variant type for a shared-component member of TicketStatusChangedEventResponseAuthor
class TicketStatusChangedEventResponseAuthor_AiAgent(TicketEventAiAgentAuthorResponse):
    type: Literal["ai_agent"] = Field(default="ai_agent")


# fernMode variant type for a shared-component member of TicketStatusChangedEventResponseAuthor
class TicketStatusChangedEventResponseAuthor_HumanAgent(
    TicketEventHumanAgentAuthorResponse
):
    type: Literal["human_agent"] = Field(default="human_agent")


# Union type for TicketStatusChangedEventResponseAuthor
# Pydantic selects the member by the value of its "type" field
TicketStatusChangedEventResponseAuthor = Annotated[
    Union[
        TicketStatusChangedEventResponseAuthor_Requester,
        TicketStatusChangedEventResponseAuthor_ThirdParty,
        TicketStatusChangedEventResponseAuthor_AiAgent,
        TicketStatusChangedEventResponseAuthor_HumanAgent,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of TicketStatusChangedEventResponseAuthor
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

TicketStatusChangedEventResponseAuthor_adapter: TypeAdapter[Any] = TypeAdapter(
    TicketStatusChangedEventResponseAuthor
)


TicketStatusChangedEventResponseType = typing.Union[
    typing.Literal["status_changed"], typing.Any
]


class TicketStatusChangedEventResponse(BaseModel):
    """TicketStatusChangedEventResponse

    :param id: id
    :type id: str
    :param visibility: visibility
    :type visibility: TicketEventVisibility
    :param author: author
    :type author: TicketStatusChangedEventResponseAuthor
    :param created_at_unix_secs: created_at_unix_secs
    :type created_at_unix_secs: int
    :param type: type
    :type type: TicketStatusChangedEventResponseType
    :param before: before
    :type before: TicketStatus
    :param after: after
    :type after: TicketStatus
    """

    id: str
    visibility: TicketEventVisibility
    author: TicketStatusChangedEventResponseAuthor
    created_at_unix_secs: int
    type: TicketStatusChangedEventResponseType = Field(default="status_changed")
    before: TicketStatus
    after: TicketStatus
