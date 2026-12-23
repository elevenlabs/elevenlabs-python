from __future__ import annotations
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
from .ticket_requester_author_request import TicketRequesterAuthorRequest
from .ticket_human_agent_author_request import TicketHumanAgentAuthorRequest


# fernMode variant type for a shared-component member of CreateTicketMessageRequestAuthor
class CreateTicketMessageRequestAuthor_Requester(TicketRequesterAuthorRequest):
    type: Literal["requester"] = Field(default="requester")


# fernMode variant type for a shared-component member of CreateTicketMessageRequestAuthor
class CreateTicketMessageRequestAuthor_HumanAgent(TicketHumanAgentAuthorRequest):
    type: Literal["human_agent"] = Field(default="human_agent")


# Union type for CreateTicketMessageRequestAuthor
# Pydantic selects the member by the value of its "type" field
CreateTicketMessageRequestAuthor = Annotated[
    Union[
        CreateTicketMessageRequestAuthor_Requester,
        CreateTicketMessageRequestAuthor_HumanAgent,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of CreateTicketMessageRequestAuthor
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

CreateTicketMessageRequestAuthor_adapter: TypeAdapter[Any] = TypeAdapter(
    CreateTicketMessageRequestAuthor
)


class CreateTicketMessageRequest(BaseModel):
    """CreateTicketMessageRequest

    :param author: author
    :type author: CreateTicketMessageRequestAuthor
    :param body: body
    :type body: str
    :param visibility: visibility
    :type visibility: TicketEventVisibility
    :param status: status, defaults to None
    :type status: TicketStatus, optional
    """

    author: CreateTicketMessageRequestAuthor
    body: str
    visibility: TicketEventVisibility
    status: Optional[TicketStatus] = Field(default=None)
