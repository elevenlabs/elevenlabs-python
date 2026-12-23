from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from typing import Dict
from .utils.base_model import BaseModel


class AgentResponseMetadataClientEventData(BaseModel):
    """AgentResponseMetadataClientEventData

    :param metadata: metadata
    :type metadata: Dict[str, Any]
    :param event_id: event_id
    :type event_id: int
    """

    metadata: Dict[str, Any]
    event_id: int
