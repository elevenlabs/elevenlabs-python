from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .rule_priority import RulePriority


class ReceptionUpdateAgentRuleRequest(BaseModel):
    """Request model for updating an existing agent rule.

    :param title: title
    :type title: str
    :param description: description
    :type description: str
    :param priority: How strictly the receptionist follows a rule., defaults to None
    :type priority: RulePriority, optional
    """

    title: str
    description: str
    priority: Optional[RulePriority] = Field(
        default=None, description="How strictly the receptionist follows a rule."
    )
