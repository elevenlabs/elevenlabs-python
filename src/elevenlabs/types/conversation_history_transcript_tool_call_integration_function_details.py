from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Dict
from .utils.base_model import BaseModel


class ConversationHistoryTranscriptToolCallIntegrationFunctionDetails(BaseModel):
    """ConversationHistoryTranscriptToolCallIntegrationFunctionDetails

    :param resolved_parameters: resolved_parameters
    :type resolved_parameters: Dict[str, str]
    """

    resolved_parameters: Dict[str, str]
