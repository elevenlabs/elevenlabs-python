from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

ConversationAgentResponseAgentResponseEventResponseType = typing.Union[
    typing.Literal["text", "voice"], typing.Any
]


class ConversationAgentResponseAgentResponseEventAttachmentsItem(BaseModel):
    """ConversationAgentResponseAgentResponseEventAttachmentsItem

    :param url: url
    :type url: str
    :param name: name
    :type name: str
    :param mime_type: mime_type, defaults to None
    :type mime_type: str, optional
    """

    url: str
    name: str
    mime_type: Optional[str] = Field(default=None)


class ConversationAgentResponseAgentResponseEvent(BaseModel):
    """ConversationAgentResponseAgentResponseEvent

    :param agent_response: agent_response
    :type agent_response: str
    :param event_id: event_id
    :type event_id: int
    :param response_id: response_id
    :type response_id: str
    :param in_response_to_ids: in_response_to_ids, defaults to None
    :type in_response_to_ids: List[str], optional
    :param response_type: response_type, defaults to None
    :type response_type: ConversationAgentResponseAgentResponseEventResponseType, optional
    :param attachments: attachments, defaults to None
    :type attachments: List[ConversationAgentResponseAgentResponseEventAttachmentsItem], optional
    """

    agent_response: str
    event_id: int
    response_id: str
    in_response_to_ids: Optional[List[str]] = Field(default=None)
    response_type: Optional[ConversationAgentResponseAgentResponseEventResponseType] = (
        Field(default=None)
    )
    attachments: Optional[
        List[ConversationAgentResponseAgentResponseEventAttachmentsItem]
    ] = Field(default=None)


ConversationAgentResponseType = typing.Union[
    typing.Literal["agent_response"], typing.Any
]


class ConversationAgentResponse(BaseModel):
    """ConversationAgentResponse

    :param agent_response_event: agent_response_event
    :type agent_response_event: ConversationAgentResponseAgentResponseEvent
    :param type: type, defaults to None
    :type type: ConversationAgentResponseType, optional
    """

    agent_response_event: ConversationAgentResponseAgentResponseEvent
    type: Optional[ConversationAgentResponseType] = Field(default=None)
