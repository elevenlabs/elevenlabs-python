from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .reception_knowledge_gap_status import ReceptionKnowledgeGapStatus


class ReceptionConversationKnowledgeGap(BaseModel):
    """ReceptionConversationKnowledgeGap

    :param knowledge_gap_id: knowledge_gap_id
    :type knowledge_gap_id: str
    :param question: What the caller asked that the receptionist could not answer.
    :type question: str
    :param answer: answer
    :type answer: str
    :param status: status
    :type status: ReceptionKnowledgeGapStatus
    :param created_at_unix: created_at_unix
    :type created_at_unix: int
    """

    knowledge_gap_id: str
    question: str = Field(
        description="What the caller asked that the receptionist could not answer."
    )
    answer: str
    status: ReceptionKnowledgeGapStatus
    created_at_unix: int
