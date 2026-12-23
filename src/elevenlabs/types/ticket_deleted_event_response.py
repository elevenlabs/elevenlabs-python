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
from .ticket_event_requester_author_response import TicketEventRequesterAuthorResponse
from .ticket_event_third_party_author_response import (
    TicketEventThirdPartyAuthorResponse,
)
from .ticket_event_ai_agent_author_response import TicketEventAiAgentAuthorResponse
from .ticket_event_human_agent_author_response import (
    TicketEventHumanAgentAuthorResponse,
)


# fernMode variant type for a shared-component member of TicketDeletedEventResponseAuthor
class TicketDeletedEventResponseAuthor_Requester(TicketEventRequesterAuthorResponse):
    type: Literal["requester"] = Field(default="requester")


# fernMode variant type for a shared-component member of TicketDeletedEventResponseAuthor
class TicketDeletedEventResponseAuthor_ThirdParty(TicketEventThirdPartyAuthorResponse):
    type: Literal["third_party"] = Field(default="third_party")


# fernMode variant type for a shared-component member of TicketDeletedEventResponseAuthor
class TicketDeletedEventResponseAuthor_AiAgent(TicketEventAiAgentAuthorResponse):
    type: Literal["ai_agent"] = Field(default="ai_agent")


# fernMode variant type for a shared-component member of TicketDeletedEventResponseAuthor
class TicketDeletedEventResponseAuthor_HumanAgent(TicketEventHumanAgentAuthorResponse):
    type: Literal["human_agent"] = Field(default="human_agent")


# Union type for TicketDeletedEventResponseAuthor
# Pydantic selects the member by the value of its "type" field
TicketDeletedEventResponseAuthor = Annotated[
    Union[
        TicketDeletedEventResponseAuthor_Requester,
        TicketDeletedEventResponseAuthor_ThirdParty,
        TicketDeletedEventResponseAuthor_AiAgent,
        TicketDeletedEventResponseAuthor_HumanAgent,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of TicketDeletedEventResponseAuthor
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

TicketDeletedEventResponseAuthor_adapter: TypeAdapter[Any] = TypeAdapter(
    TicketDeletedEventResponseAuthor
)


TicketDeletedEventResponseType = typing.Union[
    typing.Literal["ticket_deleted"], typing.Any
]


class TicketDeletedEventResponse(BaseModel):
    """TicketDeletedEventResponse

    :param id: id
    :type id: str
    :param visibility: visibility
    :type visibility: TicketEventVisibility
    :param author: author
    :type author: TicketDeletedEventResponseAuthor
    :param created_at_unix_secs: created_at_unix_secs
    :type created_at_unix_secs: int
    :param type: type
    :type type: TicketDeletedEventResponseType
    """

    id: str
    visibility: TicketEventVisibility
    author: TicketDeletedEventResponseAuthor
    created_at_unix_secs: int
    type: TicketDeletedEventResponseType = Field(default="ticket_deleted")
