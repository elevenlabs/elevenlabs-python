from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .rule_priority import RulePriority


class AgentRule(BaseModel):
    """A single behavioral rule for the agent.

    :param title: title
    :type title: str
    :param description: description
    :type description: str
    :param priority: How strictly the receptionist follows a rule., defaults to None
    :type priority: RulePriority, optional
    :param id: ID of the rule., defaults to None
    :type id: str, optional
    :param created_at_unix: Unix timestamp (seconds since epoch), defaults to None
    :type created_at_unix: int, optional
    :param updated_at_unix: When the rule was last edited, as a Unix timestamp in seconds; unset until its first edit., defaults to None
    :type updated_at_unix: int, optional
    """

    title: str
    description: str
    priority: Optional[RulePriority] = Field(
        default=None, description="How strictly the receptionist follows a rule."
    )
    id: Optional[str] = Field(default=None, description="ID of the rule.")
    created_at_unix: Optional[int] = Field(
        default=None, description="Unix timestamp (seconds since epoch)"
    )
    updated_at_unix: Optional[int] = Field(
        default=None,
        description="When the rule was last edited, as a Unix timestamp in seconds; unset until its first edit.",
    )
