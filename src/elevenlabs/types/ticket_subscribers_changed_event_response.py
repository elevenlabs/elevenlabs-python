from __future__ import annotations
import typing
from typing import Union
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from typing import Literal
from .utils.base_model import BaseModel
from .ticket_event_visibility import TicketEventVisibility
from .ticket_subscriber_response import TicketSubscriberResponse
from .ticket_event_requester_author_response import TicketEventRequesterAuthorResponse
from .ticket_event_third_party_author_response import (
    TicketEventThirdPartyAuthorResponse,
)
from .ticket_event_ai_agent_author_response import TicketEventAiAgentAuthorResponse
from .ticket_event_human_agent_author_response import (
    TicketEventHumanAgentAuthorResponse,
)


# fernMode variant type for a shared-component member of TicketSubscribersChangedEventResponseAuthor
class TicketSubscribersChangedEventResponseAuthor_Requester(
    TicketEventRequesterAuthorResponse
):
    type: Literal["requester"] = Field(default="requester")


# fernMode variant type for a shared-component member of TicketSubscribersChangedEventResponseAuthor
class TicketSubscribersChangedEventResponseAuthor_ThirdParty(
    TicketEventThirdPartyAuthorResponse
):
    type: Literal["third_party"] = Field(default="third_party")


# fernMode variant type for a shared-component member of TicketSubscribersChangedEventResponseAuthor
class TicketSubscribersChangedEventResponseAuthor_AiAgent(
    TicketEventAiAgentAuthorResponse
):
    type: Literal["ai_agent"] = Field(default="ai_agent")


# fernMode variant type for a shared-component member of TicketSubscribersChangedEventResponseAuthor
class TicketSubscribersChangedEventResponseAuthor_HumanAgent(
    TicketEventHumanAgentAuthorResponse
):
    type: Literal["human_agent"] = Field(default="human_agent")


# Union type for TicketSubscribersChangedEventResponseAuthor
# Pydantic selects the member by the value of its "type" field
TicketSubscribersChangedEventResponseAuthor = Annotated[
    Union[
        TicketSubscribersChangedEventResponseAuthor_Requester,
        TicketSubscribersChangedEventResponseAuthor_ThirdParty,
        TicketSubscribersChangedEventResponseAuthor_AiAgent,
        TicketSubscribersChangedEventResponseAuthor_HumanAgent,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of TicketSubscribersChangedEventResponseAuthor
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

TicketSubscribersChangedEventResponseAuthor_adapter: TypeAdapter[Any] = TypeAdapter(
    TicketSubscribersChangedEventResponseAuthor
)


TicketSubscribersChangedEventResponseType = typing.Union[
    typing.Literal["subscribers_changed"], typing.Any
]


class TicketSubscribersChangedEventResponse(BaseModel):
    """TicketSubscribersChangedEventResponse

    :param id: id
    :type id: str
    :param visibility: visibility
    :type visibility: TicketEventVisibility
    :param author: author
    :type author: TicketSubscribersChangedEventResponseAuthor
    :param created_at_unix_secs: created_at_unix_secs
    :type created_at_unix_secs: int
    :param type: type
    :type type: TicketSubscribersChangedEventResponseType
    :param before: before
    :type before: List[TicketSubscriberResponse]
    :param after: after
    :type after: List[TicketSubscriberResponse]
    """

    id: str
    visibility: TicketEventVisibility
    author: TicketSubscribersChangedEventResponseAuthor
    created_at_unix_secs: int
    type: TicketSubscribersChangedEventResponseType = Field(
        default="subscribers_changed"
    )
    before: List[TicketSubscriberResponse]
    after: List[TicketSubscriberResponse]
