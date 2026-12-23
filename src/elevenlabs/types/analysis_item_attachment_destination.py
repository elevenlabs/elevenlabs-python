from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class AnalysisItemAttachmentDestination(BaseModel):
    """AnalysisItemAttachmentDestination

    :param agent_id: agent_id
    :type agent_id: str
    :param branch_id: branch_id
    :type branch_id: str
    """

    agent_id: str
    branch_id: str
