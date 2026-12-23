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
from .ticket_message_event_response import TicketMessageEventResponse
from .ticket_created_event_response import TicketCreatedEventResponse
from .ticket_deleted_event_response import TicketDeletedEventResponse
from .ticket_archived_event_response import TicketArchivedEventResponse
from .ticket_assignee_changed_event_response import TicketAssigneeChangedEventResponse
from .ticket_secondary_assignee_changed_event_response import (
    TicketSecondaryAssigneeChangedEventResponse,
)
from .ticket_subscribers_changed_event_response import (
    TicketSubscribersChangedEventResponse,
)
from .ticket_subject_changed_event_response import TicketSubjectChangedEventResponse
from .ticket_priority_changed_event_response import TicketPriorityChangedEventResponse
from .ticket_status_changed_event_response import TicketStatusChangedEventResponse
from .ticket_deadline_changed_event_response import TicketDeadlineChangedEventResponse
from .ticket_tag_ids_changed_event_response import TicketTagIdsChangedEventResponse


# fernMode variant type for a shared-component member of GetTicketResponseAssignee
class GetTicketResponseAssignee_AiAgent(TicketAiAgentAssigneeResponse):
    type: Literal["ai_agent"] = Field(default="ai_agent")


# fernMode variant type for a shared-component member of GetTicketResponseAssignee
class GetTicketResponseAssignee_HumanAgent(TicketHumanAgentAssigneeResponse):
    type: Literal["human_agent"] = Field(default="human_agent")


# Union type for GetTicketResponseAssignee
# Pydantic selects the member by the value of its "type" field
GetTicketResponseAssignee = Annotated[
    Union[GetTicketResponseAssignee_AiAgent, GetTicketResponseAssignee_HumanAgent],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of GetTicketResponseAssignee
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

GetTicketResponseAssignee_adapter: TypeAdapter[Any] = TypeAdapter(
    GetTicketResponseAssignee
)


# fernMode variant type for a shared-component member of GetTicketResponseSecondaryAssignee
class GetTicketResponseSecondaryAssignee_AiAgent(TicketAiAgentAssigneeResponse):
    type: Literal["ai_agent"] = Field(default="ai_agent")


# fernMode variant type for a shared-component member of GetTicketResponseSecondaryAssignee
class GetTicketResponseSecondaryAssignee_HumanAgent(TicketHumanAgentAssigneeResponse):
    type: Literal["human_agent"] = Field(default="human_agent")


# Union type for GetTicketResponseSecondaryAssignee
# Pydantic selects the member by the value of its "type" field
GetTicketResponseSecondaryAssignee = Annotated[
    Union[
        GetTicketResponseSecondaryAssignee_AiAgent,
        GetTicketResponseSecondaryAssignee_HumanAgent,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of GetTicketResponseSecondaryAssignee
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

GetTicketResponseSecondaryAssignee_adapter: TypeAdapter[Any] = TypeAdapter(
    GetTicketResponseSecondaryAssignee
)


# fernMode variant type for a shared-component member of GetTicketResponseEventsItem
class GetTicketResponseEventsItem_Message(TicketMessageEventResponse):
    type: Literal["message"] = Field(default="message")


# fernMode variant type for a shared-component member of GetTicketResponseEventsItem
class GetTicketResponseEventsItem_TicketCreated(TicketCreatedEventResponse):
    type: Literal["ticket_created"] = Field(default="ticket_created")


# fernMode variant type for a shared-component member of GetTicketResponseEventsItem
class GetTicketResponseEventsItem_TicketDeleted(TicketDeletedEventResponse):
    type: Literal["ticket_deleted"] = Field(default="ticket_deleted")


# fernMode variant type for a shared-component member of GetTicketResponseEventsItem
class GetTicketResponseEventsItem_TicketArchived(TicketArchivedEventResponse):
    type: Literal["ticket_archived"] = Field(default="ticket_archived")


# fernMode variant type for a shared-component member of GetTicketResponseEventsItem
class GetTicketResponseEventsItem_AssigneeChanged(TicketAssigneeChangedEventResponse):
    type: Literal["assignee_changed"] = Field(default="assignee_changed")


# fernMode variant type for a shared-component member of GetTicketResponseEventsItem
class GetTicketResponseEventsItem_SecondaryAssigneeChanged(
    TicketSecondaryAssigneeChangedEventResponse
):
    type: Literal["secondary_assignee_changed"] = Field(
        default="secondary_assignee_changed"
    )


# fernMode variant type for a shared-component member of GetTicketResponseEventsItem
class GetTicketResponseEventsItem_SubscribersChanged(
    TicketSubscribersChangedEventResponse
):
    type: Literal["subscribers_changed"] = Field(default="subscribers_changed")


# fernMode variant type for a shared-component member of GetTicketResponseEventsItem
class GetTicketResponseEventsItem_SubjectChanged(TicketSubjectChangedEventResponse):
    type: Literal["subject_changed"] = Field(default="subject_changed")


# fernMode variant type for a shared-component member of GetTicketResponseEventsItem
class GetTicketResponseEventsItem_PriorityChanged(TicketPriorityChangedEventResponse):
    type: Literal["priority_changed"] = Field(default="priority_changed")


# fernMode variant type for a shared-component member of GetTicketResponseEventsItem
class GetTicketResponseEventsItem_StatusChanged(TicketStatusChangedEventResponse):
    type: Literal["status_changed"] = Field(default="status_changed")


# fernMode variant type for a shared-component member of GetTicketResponseEventsItem
class GetTicketResponseEventsItem_DeadlineChanged(TicketDeadlineChangedEventResponse):
    type: Literal["deadline_changed"] = Field(default="deadline_changed")


# fernMode variant type for a shared-component member of GetTicketResponseEventsItem
class GetTicketResponseEventsItem_TagIdsChanged(TicketTagIdsChangedEventResponse):
    type: Literal["tag_ids_changed"] = Field(default="tag_ids_changed")


# Union type for GetTicketResponseEventsItem
# Pydantic selects the member by the value of its "type" field
GetTicketResponseEventsItem = Annotated[
    Union[
        GetTicketResponseEventsItem_Message,
        GetTicketResponseEventsItem_TicketCreated,
        GetTicketResponseEventsItem_TicketDeleted,
        GetTicketResponseEventsItem_TicketArchived,
        GetTicketResponseEventsItem_AssigneeChanged,
        GetTicketResponseEventsItem_SecondaryAssigneeChanged,
        GetTicketResponseEventsItem_SubscribersChanged,
        GetTicketResponseEventsItem_SubjectChanged,
        GetTicketResponseEventsItem_PriorityChanged,
        GetTicketResponseEventsItem_StatusChanged,
        GetTicketResponseEventsItem_DeadlineChanged,
        GetTicketResponseEventsItem_TagIdsChanged,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of GetTicketResponseEventsItem
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

GetTicketResponseEventsItem_adapter: TypeAdapter[Any] = TypeAdapter(
    GetTicketResponseEventsItem
)


class GetTicketResponse(BaseModel):
    """GetTicketResponse

    :param id: id
    :type id: str
    :param subject: subject
    :type subject: str
    :param description: description
    :type description: str
    :param status: status
    :type status: TicketStatus
    :param priority: priority
    :type priority: TicketPriority
    :param requester: requester
    :type requester: TicketRequesterResponse
    :param tag_ids: tag_ids
    :type tag_ids: List[str]
    :param assignee: assignee
    :type assignee: GetTicketResponseAssignee
    :param secondary_assignee: secondary_assignee
    :type secondary_assignee: GetTicketResponseSecondaryAssignee
    :param subscribers: subscribers
    :type subscribers: List[TicketSubscriberResponse]
    :param sla: sla
    :type sla: TicketSlaSummaryResponse
    :param deadline_at_unix_secs: deadline_at_unix_secs
    :type deadline_at_unix_secs: int
    :param created_at_unix_secs: created_at_unix_secs
    :type created_at_unix_secs: int
    :param updated_at_unix_secs: updated_at_unix_secs
    :type updated_at_unix_secs: int
    :param events: events
    :type events: List[GetTicketResponseEventsItem]
    """

    id: str
    subject: str
    description: Optional[str]
    status: TicketStatus
    priority: TicketPriority
    requester: TicketRequesterResponse
    tag_ids: List[str]
    assignee: Optional[GetTicketResponseAssignee]
    secondary_assignee: Optional[GetTicketResponseSecondaryAssignee]
    subscribers: List[TicketSubscriberResponse]
    sla: TicketSlaSummaryResponse
    deadline_at_unix_secs: Optional[int]
    created_at_unix_secs: int
    updated_at_unix_secs: int
    events: List[GetTicketResponseEventsItem]
