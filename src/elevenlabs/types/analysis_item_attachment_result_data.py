from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .analysis_item_attachment_action import AnalysisItemAttachmentAction


class AnalysisItemAttachmentResultData(BaseModel):
    """AnalysisItemAttachmentResultData

    :param agent_id: agent_id
    :type agent_id: str
    :param branch_id: branch_id
    :type branch_id: str
    :param action: action
    :type action: AnalysisItemAttachmentAction
    :param changed: changed
    :type changed: bool
    """

    agent_id: str
    branch_id: str
    action: AnalysisItemAttachmentAction
    changed: bool
