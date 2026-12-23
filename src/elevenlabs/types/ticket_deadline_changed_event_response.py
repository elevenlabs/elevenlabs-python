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


# fernMode variant type for a shared-component member of TicketDeadlineChangedEventResponseAuthor
class TicketDeadlineChangedEventResponseAuthor_Requester(
    TicketEventRequesterAuthorResponse
):
    type: Literal["requester"] = Field(default="requester")


# fernMode variant type for a shared-component member of TicketDeadlineChangedEventResponseAuthor
class TicketDeadlineChangedEventResponseAuthor_ThirdParty(
    TicketEventThirdPartyAuthorResponse
):
    type: Literal["third_party"] = Field(default="third_party")


# fernMode variant type for a shared-component member of TicketDeadlineChangedEventResponseAuthor
class TicketDeadlineChangedEventResponseAuthor_AiAgent(
    TicketEventAiAgentAuthorResponse
):
    type: Literal["ai_agent"] = Field(default="ai_agent")


# fernMode variant type for a shared-component member of TicketDeadlineChangedEventResponseAuthor
class TicketDeadlineChangedEventResponseAuthor_HumanAgent(
    TicketEventHumanAgentAuthorResponse
):
    type: Literal["human_agent"] = Field(default="human_agent")


# Union type for TicketDeadlineChangedEventResponseAuthor
# Pydantic selects the member by the value of its "type" field
TicketDeadlineChangedEventResponseAuthor = Annotated[
    Union[
        TicketDeadlineChangedEventResponseAuthor_Requester,
        TicketDeadlineChangedEventResponseAuthor_ThirdParty,
        TicketDeadlineChangedEventResponseAuthor_AiAgent,
        TicketDeadlineChangedEventResponseAuthor_HumanAgent,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of TicketDeadlineChangedEventResponseAuthor
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

TicketDeadlineChangedEventResponseAuthor_adapter: TypeAdapter[Any] = TypeAdapter(
    TicketDeadlineChangedEventResponseAuthor
)


TicketDeadlineChangedEventResponseType = typing.Union[
    typing.Literal["deadline_changed"], typing.Any
]


class TicketDeadlineChangedEventResponse(BaseModel):
    """TicketDeadlineChangedEventResponse

    :param id: id
    :type id: str
    :param visibility: visibility
    :type visibility: TicketEventVisibility
    :param author: author
    :type author: TicketDeadlineChangedEventResponseAuthor
    :param created_at_unix_secs: created_at_unix_secs
    :type created_at_unix_secs: int
    :param type: type
    :type type: TicketDeadlineChangedEventResponseType
    :param before: before
    :type before: int
    :param after: after
    :type after: int
    """

    id: str
    visibility: TicketEventVisibility
    author: TicketDeadlineChangedEventResponseAuthor
    created_at_unix_secs: int
    type: TicketDeadlineChangedEventResponseType = Field(default="deadline_changed")
    before: Optional[int]
    after: Optional[int]
