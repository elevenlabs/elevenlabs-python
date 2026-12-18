from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .resource_access_info import ResourceAccessInfo
from .realtime_conversation_group_sharing_summary import (
    RealtimeConversationGroupSharingSummary,
)


class RealtimeConversationGroupResponseModel(BaseModel):
    """RealtimeConversationGroupResponseModel

    :param id: id
    :type id: str
    :param title: title
    :type title: str
    :param description: description
    :type description: str
    :param access_info: access_info
    :type access_info: ResourceAccessInfo
    :param sharing: How widely a group is shared, besides its owner and workspace admins (who always have access).
    :type sharing: RealtimeConversationGroupSharingSummary
    :param created_at_unix_secs: created_at_unix_secs
    :type created_at_unix_secs: int
    """

    id: str
    title: str
    description: Optional[str]
    access_info: ResourceAccessInfo
    sharing: RealtimeConversationGroupSharingSummary = Field(
        description="How widely a group is shared, besides its owner and workspace admins (who always have access)."
    )
    created_at_unix_secs: int
