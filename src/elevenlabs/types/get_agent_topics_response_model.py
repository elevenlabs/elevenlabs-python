from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .agent_topic_response_model import AgentTopicResponseModel


class GetAgentTopicsResponseModel(BaseModel):
    """GetAgentTopicsResponseModel

    :param topics: topics
    :type topics: List[AgentTopicResponseModel]
    :param window_start_unix_secs: window_start_unix_secs
    :type window_start_unix_secs: int
    :param window_end_unix_secs: window_end_unix_secs
    :type window_end_unix_secs: int
    :param aggregated_run_count: Number of daily topic-discovery runs the returned metrics were summed over., defaults to None
    :type aggregated_run_count: int, optional
    :param has_more: has_more, defaults to None
    :type has_more: bool, optional
    :param next_cursor: next_cursor, defaults to None
    :type next_cursor: str, optional
    """

    topics: List[AgentTopicResponseModel]
    window_start_unix_secs: int
    window_end_unix_secs: int
    aggregated_run_count: Optional[int] = Field(
        default=None,
        description="Number of daily topic-discovery runs the returned metrics were summed over.",
    )
    has_more: Optional[bool] = Field(default=None)
    next_cursor: Optional[str] = Field(default=None)
