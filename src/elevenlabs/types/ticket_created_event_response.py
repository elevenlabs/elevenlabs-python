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


# fernMode variant type for a shared-component member of TicketCreatedEventResponseAuthor
class TicketCreatedEventResponseAuthor_Requester(TicketEventRequesterAuthorResponse):
    type: Literal["requester"] = Field(default="requester")


# fernMode variant type for a shared-component member of TicketCreatedEventResponseAuthor
class TicketCreatedEventResponseAuthor_ThirdParty(TicketEventThirdPartyAuthorResponse):
    type: Literal["third_party"] = Field(default="third_party")


# fernMode variant type for a shared-component member of TicketCreatedEventResponseAuthor
class TicketCreatedEventResponseAuthor_AiAgent(TicketEventAiAgentAuthorResponse):
    type: Literal["ai_agent"] = Field(default="ai_agent")


# fernMode variant type for a shared-component member of TicketCreatedEventResponseAuthor
class TicketCreatedEventResponseAuthor_HumanAgent(TicketEventHumanAgentAuthorResponse):
    type: Literal["human_agent"] = Field(default="human_agent")


# Union type for TicketCreatedEventResponseAuthor
# Pydantic selects the member by the value of its "type" field
TicketCreatedEventResponseAuthor = Annotated[
    Union[
        TicketCreatedEventResponseAuthor_Requester,
        TicketCreatedEventResponseAuthor_ThirdParty,
        TicketCreatedEventResponseAuthor_AiAgent,
        TicketCreatedEventResponseAuthor_HumanAgent,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of TicketCreatedEventResponseAuthor
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

TicketCreatedEventResponseAuthor_adapter: TypeAdapter[Any] = TypeAdapter(
    TicketCreatedEventResponseAuthor
)


TicketCreatedEventResponseType = typing.Union[
    typing.Literal["ticket_created"], typing.Any
]


class TicketCreatedEventResponse(BaseModel):
    """TicketCreatedEventResponse

    :param id: id
    :type id: str
    :param visibility: visibility
    :type visibility: TicketEventVisibility
    :param author: author
    :type author: TicketCreatedEventResponseAuthor
    :param created_at_unix_secs: created_at_unix_secs
    :type created_at_unix_secs: int
    :param type: type
    :type type: TicketCreatedEventResponseType
    :param priority: priority
    :type priority: TicketPriority
    """

    id: str
    visibility: TicketEventVisibility
    author: TicketCreatedEventResponseAuthor
    created_at_unix_secs: int
    type: TicketCreatedEventResponseType = Field(default="ticket_created")
    priority: TicketPriority
