from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

ZendeskPlatformMetadataConversationInitiationSource = typing.Union[
    typing.Literal["zendesk_integration"], typing.Any
]


class ZendeskPlatformMetadata(BaseModel):
    """ZendeskPlatformMetadata

    :param conversation_initiation_source: conversation_initiation_source, defaults to None
    :type conversation_initiation_source: ZendeskPlatformMetadataConversationInitiationSource, optional
    :param ticket_id: ticket_id
    :type ticket_id: str
    """

    conversation_initiation_source: Optional[
        ZendeskPlatformMetadataConversationInitiationSource
    ] = Field(default=None)
    ticket_id: str
