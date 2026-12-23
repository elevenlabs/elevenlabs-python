from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class DeleteAgentHoldAudioResponseModel(BaseModel):
    """DeleteAgentHoldAudioResponseModel

    :param agent_id: agent_id
    :type agent_id: str
    """

    agent_id: str
