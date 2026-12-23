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
from .ticket_status import TicketStatus
from .ticket_priority import TicketPriority
from .ticket_requester_response import TicketRequesterResponse
from .ticket_subscriber_response import TicketSubscriberResponse
from .ticket_sla_summary_response import TicketSlaSummaryResponse
from .ticket_ai_agent_assignee_response import TicketAiAgentAssigneeResponse
from .ticket_human_agent_assignee_response import TicketHumanAgentAssigneeResponse


# fernMode variant type for a shared-component member of TicketListItemResponseAssignee
class TicketListItemResponseAssignee_AiAgent(TicketAiAgentAssigneeResponse):
    type: Literal["ai_agent"] = Field(default="ai_agent")


# fernMode variant type for a shared-component member of TicketListItemResponseAssignee
class TicketListItemResponseAssignee_HumanAgent(TicketHumanAgentAssigneeResponse):
    type: Literal["human_agent"] = Field(default="human_agent")


# Union type for TicketListItemResponseAssignee
# Pydantic selects the member by the value of its "type" field
TicketListItemResponseAssignee = Annotated[
    Union[
        TicketListItemResponseAssignee_AiAgent,
        TicketListItemResponseAssignee_HumanAgent,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of TicketListItemResponseAssignee
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

TicketListItemResponseAssignee_adapter: TypeAdapter[Any] = TypeAdapter(
    TicketListItemResponseAssignee
)


# fernMode variant type for a shared-component member of TicketListItemResponseSecondaryAssignee
class TicketListItemResponseSecondaryAssignee_AiAgent(TicketAiAgentAssigneeResponse):
    type: Literal["ai_agent"] = Field(default="ai_agent")


# fernMode variant type for a shared-component member of TicketListItemResponseSecondaryAssignee
class TicketListItemResponseSecondaryAssignee_HumanAgent(
    TicketHumanAgentAssigneeResponse
):
    type: Literal["human_agent"] = Field(default="human_agent")


# Union type for TicketListItemResponseSecondaryAssignee
# Pydantic selects the member by the value of its "type" field
TicketListItemResponseSecondaryAssignee = Annotated[
    Union[
        TicketListItemResponseSecondaryAssignee_AiAgent,
        TicketListItemResponseSecondaryAssignee_HumanAgent,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of TicketListItemResponseSecondaryAssignee
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

TicketListItemResponseSecondaryAssignee_adapter: TypeAdapter[Any] = TypeAdapter(
    TicketListItemResponseSecondaryAssignee
)


class TicketListItemResponse(BaseModel):
    """TicketListItemResponse

    :param id: id
    :type id: str
    :param subject: subject
    :type subject: str
    :param status: status
    :type status: TicketStatus
    :param priority: priority
    :type priority: TicketPriority
    :param requester: requester
    :type requester: TicketRequesterResponse
    :param assignee: assignee
    :type assignee: TicketListItemResponseAssignee
    :param secondary_assignee: secondary_assignee
    :type secondary_assignee: TicketListItemResponseSecondaryAssignee
    :param subscribers: subscribers
    :type subscribers: List[TicketSubscriberResponse]
    :param tag_ids: tag_ids
    :type tag_ids: List[str]
    :param sla: sla
    :type sla: TicketSlaSummaryResponse
    :param deadline_at_unix_secs: deadline_at_unix_secs
    :type deadline_at_unix_secs: int
    :param created_at_unix_secs: created_at_unix_secs
    :type created_at_unix_secs: int
    :param updated_at_unix_secs: updated_at_unix_secs
    :type updated_at_unix_secs: int
    """

    id: str
    subject: str
    status: TicketStatus
    priority: TicketPriority
    requester: TicketRequesterResponse
    assignee: Optional[TicketListItemResponseAssignee]
    secondary_assignee: Optional[TicketListItemResponseSecondaryAssignee]
    subscribers: List[TicketSubscriberResponse]
    tag_ids: List[str]
    sla: Optional[TicketSlaSummaryResponse]
    deadline_at_unix_secs: Optional[int]
    created_at_unix_secs: int
    updated_at_unix_secs: int
