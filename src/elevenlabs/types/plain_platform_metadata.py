from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

PlainPlatformMetadataConversationInitiationSource = typing.Union[
    typing.Literal["plain_integration"], typing.Any
]


class PlainPlatformMetadata(BaseModel):
    """PlainPlatformMetadata

    :param conversation_initiation_source: conversation_initiation_source, defaults to None
    :type conversation_initiation_source: PlainPlatformMetadataConversationInitiationSource, optional
    :param thread_id: thread_id
    :type thread_id: str
    :param workspace_id: workspace_id
    :type workspace_id: str
    """

    conversation_initiation_source: Optional[
        PlainPlatformMetadataConversationInitiationSource
    ] = Field(default=None)
    thread_id: str
    workspace_id: str
