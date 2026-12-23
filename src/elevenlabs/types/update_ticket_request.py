from __future__ import annotations
from enum import Enum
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
from .ticket_subscriber_request import TicketSubscriberRequest
from .ticket_ai_agent_assignee_request import TicketAiAgentAssigneeRequest
from .ticket_human_agent_assignee_request import TicketHumanAgentAssigneeRequest


class UpdateTicketRequestArchived(Enum):
    """An enumeration representing different categories.

    :cvar TRUE: True
    :vartype TRUE: str
    """

    TRUE = True

    @staticmethod
    def list():
        """Lists all enum values.

        :return: A list of all enum values.
        :rtype: list
        """
        return list(
            map(lambda x: x.value, UpdateTicketRequestArchived._member_map_.values())
        )


# fernMode variant type for a shared-component member of UpdateTicketRequestAssignee
class UpdateTicketRequestAssignee_AiAgent(TicketAiAgentAssigneeRequest):
    type: Literal["ai_agent"] = Field(default="ai_agent")


# fernMode variant type for a shared-component member of UpdateTicketRequestAssignee
class UpdateTicketRequestAssignee_HumanAgent(TicketHumanAgentAssigneeRequest):
    type: Literal["human_agent"] = Field(default="human_agent")


# Union type for UpdateTicketRequestAssignee
# Pydantic selects the member by the value of its "type" field
UpdateTicketRequestAssignee = Annotated[
    Union[UpdateTicketRequestAssignee_AiAgent, UpdateTicketRequestAssignee_HumanAgent],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of UpdateTicketRequestAssignee
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

UpdateTicketRequestAssignee_adapter: TypeAdapter[Any] = TypeAdapter(
    UpdateTicketRequestAssignee
)


# fernMode variant type for a shared-component member of UpdateTicketRequestSecondaryAssignee
class UpdateTicketRequestSecondaryAssignee_AiAgent(TicketAiAgentAssigneeRequest):
    type: Literal["ai_agent"] = Field(default="ai_agent")


# fernMode variant type for a shared-component member of UpdateTicketRequestSecondaryAssignee
class UpdateTicketRequestSecondaryAssignee_HumanAgent(TicketHumanAgentAssigneeRequest):
    type: Literal["human_agent"] = Field(default="human_agent")


# Union type for UpdateTicketRequestSecondaryAssignee
# Pydantic selects the member by the value of its "type" field
UpdateTicketRequestSecondaryAssignee = Annotated[
    Union[
        UpdateTicketRequestSecondaryAssignee_AiAgent,
        UpdateTicketRequestSecondaryAssignee_HumanAgent,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of UpdateTicketRequestSecondaryAssignee
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

UpdateTicketRequestSecondaryAssignee_adapter: TypeAdapter[Any] = TypeAdapter(
    UpdateTicketRequestSecondaryAssignee
)


class UpdateTicketRequest(BaseModel):
    """UpdateTicketRequest

    :param archived: archived, defaults to None
    :type archived: UpdateTicketRequestArchived, optional
    :param subject: subject, defaults to None
    :type subject: str, optional
    :param status: status, defaults to None
    :type status: TicketStatus, optional
    :param priority: priority, defaults to None
    :type priority: TicketPriority, optional
    :param deadline_at_unix_secs: deadline_at_unix_secs, defaults to None
    :type deadline_at_unix_secs: int, optional
    :param tag_ids: tag_ids, defaults to None
    :type tag_ids: List[str], optional
    :param assignee: assignee, defaults to None
    :type assignee: UpdateTicketRequestAssignee, optional
    :param secondary_assignee: secondary_assignee, defaults to None
    :type secondary_assignee: UpdateTicketRequestSecondaryAssignee, optional
    :param subscribers: subscribers, defaults to None
    :type subscribers: List[TicketSubscriberRequest], optional
    """

    archived: Optional[UpdateTicketRequestArchived] = Field(default=None)
    subject: Optional[str] = Field(default=None)
    status: Optional[TicketStatus] = Field(default=None)
    priority: Optional[TicketPriority] = Field(default=None)
    deadline_at_unix_secs: Optional[int] = Field(default=None)
    tag_ids: Optional[List[str]] = Field(default=None)
    assignee: Optional[UpdateTicketRequestAssignee] = Field(default=None)
    secondary_assignee: Optional[UpdateTicketRequestSecondaryAssignee] = Field(
        default=None
    )
    subscribers: Optional[List[TicketSubscriberRequest]] = Field(default=None)
