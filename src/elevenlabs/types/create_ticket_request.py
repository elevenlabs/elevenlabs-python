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
from .ticket_priority import TicketPriority
from .ticket_subscriber_request import TicketSubscriberRequest
from .ticket_requester_by_user_id_request import TicketRequesterByUserIdRequest
from .ticket_requester_by_email_request import TicketRequesterByEmailRequest
from .ticket_requester_by_slack_request import TicketRequesterBySlackRequest
from .ticket_requester_author_request import TicketRequesterAuthorRequest
from .ticket_human_agent_author_request import TicketHumanAgentAuthorRequest
from .ticket_ai_agent_assignee_request import TicketAiAgentAssigneeRequest
from .ticket_human_agent_assignee_request import TicketHumanAgentAssigneeRequest


# fernMode variant type for a shared-component member of CreateTicketRequestRequester
class CreateTicketRequestRequester_UserId(TicketRequesterByUserIdRequest):
    type: Literal["user_id"] = Field(default="user_id")


# fernMode variant type for a shared-component member of CreateTicketRequestRequester
class CreateTicketRequestRequester_Email(TicketRequesterByEmailRequest):
    type: Literal["email"] = Field(default="email")


# fernMode variant type for a shared-component member of CreateTicketRequestRequester
class CreateTicketRequestRequester_Slack(TicketRequesterBySlackRequest):
    type: Literal["slack"] = Field(default="slack")


# Union type for CreateTicketRequestRequester
# Pydantic selects the member by the value of its "type" field
CreateTicketRequestRequester = Annotated[
    Union[
        CreateTicketRequestRequester_UserId,
        CreateTicketRequestRequester_Email,
        CreateTicketRequestRequester_Slack,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of CreateTicketRequestRequester
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

CreateTicketRequestRequester_adapter: TypeAdapter[Any] = TypeAdapter(
    CreateTicketRequestRequester
)


# fernMode variant type for a shared-component member of CreateTicketRequestAuthor
class CreateTicketRequestAuthor_Requester(TicketRequesterAuthorRequest):
    type: Literal["requester"] = Field(default="requester")


# fernMode variant type for a shared-component member of CreateTicketRequestAuthor
class CreateTicketRequestAuthor_HumanAgent(TicketHumanAgentAuthorRequest):
    type: Literal["human_agent"] = Field(default="human_agent")


# Union type for CreateTicketRequestAuthor
# Pydantic selects the member by the value of its "type" field
CreateTicketRequestAuthor = Annotated[
    Union[CreateTicketRequestAuthor_Requester, CreateTicketRequestAuthor_HumanAgent],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of CreateTicketRequestAuthor
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

CreateTicketRequestAuthor_adapter: TypeAdapter[Any] = TypeAdapter(
    CreateTicketRequestAuthor
)


# fernMode variant type for a shared-component member of CreateTicketRequestAssignee
class CreateTicketRequestAssignee_AiAgent(TicketAiAgentAssigneeRequest):
    type: Literal["ai_agent"] = Field(default="ai_agent")


# fernMode variant type for a shared-component member of CreateTicketRequestAssignee
class CreateTicketRequestAssignee_HumanAgent(TicketHumanAgentAssigneeRequest):
    type: Literal["human_agent"] = Field(default="human_agent")


# Union type for CreateTicketRequestAssignee
# Pydantic selects the member by the value of its "type" field
CreateTicketRequestAssignee = Annotated[
    Union[CreateTicketRequestAssignee_AiAgent, CreateTicketRequestAssignee_HumanAgent],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of CreateTicketRequestAssignee
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

CreateTicketRequestAssignee_adapter: TypeAdapter[Any] = TypeAdapter(
    CreateTicketRequestAssignee
)


# fernMode variant type for a shared-component member of CreateTicketRequestSecondaryAssignee
class CreateTicketRequestSecondaryAssignee_AiAgent(TicketAiAgentAssigneeRequest):
    type: Literal["ai_agent"] = Field(default="ai_agent")


# fernMode variant type for a shared-component member of CreateTicketRequestSecondaryAssignee
class CreateTicketRequestSecondaryAssignee_HumanAgent(TicketHumanAgentAssigneeRequest):
    type: Literal["human_agent"] = Field(default="human_agent")


# Union type for CreateTicketRequestSecondaryAssignee
# Pydantic selects the member by the value of its "type" field
CreateTicketRequestSecondaryAssignee = Annotated[
    Union[
        CreateTicketRequestSecondaryAssignee_AiAgent,
        CreateTicketRequestSecondaryAssignee_HumanAgent,
    ],
    Field(discriminator="type"),
]
# TypeAdapter for runtime validation of CreateTicketRequestSecondaryAssignee
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

CreateTicketRequestSecondaryAssignee_adapter: TypeAdapter[Any] = TypeAdapter(
    CreateTicketRequestSecondaryAssignee
)


class CreateTicketRequest(BaseModel):
    """CreateTicketRequest

    :param requester: requester
    :type requester: CreateTicketRequestRequester
    :param author: author
    :type author: CreateTicketRequestAuthor
    :param subject: subject
    :type subject: str
    :param description: description, defaults to None
    :type description: str, optional
    :param priority: priority, defaults to None
    :type priority: TicketPriority, optional
    :param deadline_at_unix_secs: deadline_at_unix_secs, defaults to None
    :type deadline_at_unix_secs: int, optional
    :param tag_ids: tag_ids, defaults to None
    :type tag_ids: List[str], optional
    :param assignee: assignee, defaults to None
    :type assignee: CreateTicketRequestAssignee, optional
    :param secondary_assignee: secondary_assignee, defaults to None
    :type secondary_assignee: CreateTicketRequestSecondaryAssignee, optional
    :param subscribers: subscribers, defaults to None
    :type subscribers: List[TicketSubscriberRequest], optional
    """

    requester: Optional[CreateTicketRequestRequester]
    author: CreateTicketRequestAuthor
    subject: str
    description: Optional[str] = Field(default=None)
    priority: Optional[TicketPriority] = Field(default=None)
    deadline_at_unix_secs: Optional[int] = Field(default=None)
    tag_ids: Optional[List[str]] = Field(default=None)
    assignee: Optional[CreateTicketRequestAssignee] = Field(default=None)
    secondary_assignee: Optional[CreateTicketRequestSecondaryAssignee] = Field(
        default=None
    )
    subscribers: Optional[List[TicketSubscriberRequest]] = Field(default=None)
