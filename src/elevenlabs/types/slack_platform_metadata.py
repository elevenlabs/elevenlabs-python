from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel

SlackPlatformMetadataConversationInitiationSource = typing.Union[
    typing.Literal["slack_integration"], typing.Any
]


class SlackPlatformMetadata(BaseModel):
    """SlackPlatformMetadata

    :param conversation_initiation_source: conversation_initiation_source, defaults to None
    :type conversation_initiation_source: SlackPlatformMetadataConversationInitiationSource, optional
    :param channel_id: channel_id
    :type channel_id: str
    :param thread_ts: thread_ts
    :type thread_ts: str
    :param slack_user_id: slack_user_id
    :type slack_user_id: str
    :param team_id: team_id
    :type team_id: str
    :param trigger_message_ts: trigger_message_ts
    :type trigger_message_ts: str
    :param channel_type: channel_type
    :type channel_type: str
    """

    conversation_initiation_source: Optional[
        SlackPlatformMetadataConversationInitiationSource
    ] = Field(default=None)
    channel_id: str
    thread_ts: str
    slack_user_id: str
    team_id: str
    trigger_message_ts: str
    channel_type: Optional[str]
