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
from .ticket_ai_agent_assignee_response import TicketAiAgentAssigneeResponse
from .ticket_human_agent_assignee_response import TicketHumanAgentAssigneeResponse


# fernMode variant type for a shared-component member of TicketAssigneeChangedEventResponseAuthor
class TicketAssigneeChangedEventResponseAuthor_Requester(
    TicketEventRequesterAuthorResponse
):
    type: Literal["requester"] = Field(default="requester")


# fernMode variant type for a shared-component member of TicketAssigneeChangedEventResponseAuthor
class TicketAssigneeChangedEventResponseAuthor_ThirdParty(
    TicketEventThirdPartyAuthorResponse
):
    type: Literal["third_party"] = Field(default="third_party")


# fernMode variant type for a shared-component member of TicketAssigneeChangedEventResponseAuthor
class TicketAssigneeChangedEventResponseAuthor_AiAgent(
    TicketEventAiAgentAuthorResponse
):
    type: Literal["ai_agent"] = Field(default="ai_agent")


# fernMode variant type for a shared-component member of TicketAssigneeChangedEventResponseAuthor
class TicketAssigneeChangedEventResponseAuthor_HumanAgent(
    TicketEventHumanAgentAuthorResponse
):
    type: Literal["human_agent"] = Field(default="human_agent")


# Union type for TicketAssigneeChangedEventResponseAuthor
# Pydantic selects the member by the value of its "type" field
TicketAssigneeChangedEventResponseAuthor = Annotated[
    Union[
        TicketAssigneeChangedEventResponseAuthor_Requester,
        TicketAssigneeChangedEventResponseAuthor_ThirdParty,
        TicketAssigneeChangedEventResponseAuthor_AiAgent,
        TicketAssigneeChangedEventResponseAuthor_HumanAgent,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of TicketAssigneeChangedEventResponseAuthor
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

TicketAssigneeChangedEventResponseAuthor_adapter: TypeAdapter[Any] = TypeAdapter(
    TicketAssigneeChangedEventResponseAuthor
)


TicketAssigneeChangedEventResponseType = typing.Union[
    typing.Literal["assignee_changed"], typing.Any
]


# fernMode variant type for a shared-component member of TicketAssigneeChangedEventResponseBefore
class TicketAssigneeChangedEventResponseBefore_AiAgent(TicketAiAgentAssigneeResponse):
    type: Literal["ai_agent"] = Field(default="ai_agent")


# fernMode variant type for a shared-component member of TicketAssigneeChangedEventResponseBefore
class TicketAssigneeChangedEventResponseBefore_HumanAgent(
    TicketHumanAgentAssigneeResponse
):
    type: Literal["human_agent"] = Field(default="human_agent")


# Union type for TicketAssigneeChangedEventResponseBefore
# Pydantic selects the member by the value of its "type" field
TicketAssigneeChangedEventResponseBefore = Annotated[
    Union[
        TicketAssigneeChangedEventResponseBefore_AiAgent,
        TicketAssigneeChangedEventResponseBefore_HumanAgent,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of TicketAssigneeChangedEventResponseBefore
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

TicketAssigneeChangedEventResponseBefore_adapter: TypeAdapter[Any] = TypeAdapter(
    TicketAssigneeChangedEventResponseBefore
)


# fernMode variant type for a shared-component member of TicketAssigneeChangedEventResponseAfter
class TicketAssigneeChangedEventResponseAfter_AiAgent(TicketAiAgentAssigneeResponse):
    type: Literal["ai_agent"] = Field(default="ai_agent")


# fernMode variant type for a shared-component member of TicketAssigneeChangedEventResponseAfter
class TicketAssigneeChangedEventResponseAfter_HumanAgent(
    TicketHumanAgentAssigneeResponse
):
    type: Literal["human_agent"] = Field(default="human_agent")


# Union type for TicketAssigneeChangedEventResponseAfter
# Pydantic selects the member by the value of its "type" field
TicketAssigneeChangedEventResponseAfter = Annotated[
    Union[
        TicketAssigneeChangedEventResponseAfter_AiAgent,
        TicketAssigneeChangedEventResponseAfter_HumanAgent,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of TicketAssigneeChangedEventResponseAfter
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

TicketAssigneeChangedEventResponseAfter_adapter: TypeAdapter[Any] = TypeAdapter(
    TicketAssigneeChangedEventResponseAfter
)


class TicketAssigneeChangedEventResponse(BaseModel):
    """TicketAssigneeChangedEventResponse

    :param id: id
    :type id: str
    :param visibility: visibility
    :type visibility: TicketEventVisibility
    :param author: author
    :type author: TicketAssigneeChangedEventResponseAuthor
    :param created_at_unix_secs: created_at_unix_secs
    :type created_at_unix_secs: int
    :param type: type
    :type type: TicketAssigneeChangedEventResponseType
    :param before: before
    :type before: TicketAssigneeChangedEventResponseBefore
    :param after: after
    :type after: TicketAssigneeChangedEventResponseAfter
    """

    id: str
    visibility: TicketEventVisibility
    author: TicketAssigneeChangedEventResponseAuthor
    created_at_unix_secs: int
    type: TicketAssigneeChangedEventResponseType = Field(default="assignee_changed")
    before: Optional[TicketAssigneeChangedEventResponseBefore]
    after: Optional[TicketAssigneeChangedEventResponseAfter]
