from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .llm_service_tier import LlmServiceTier


class LlmUsageCalculatorPublicRequestModel(BaseModel):
    """LlmUsageCalculatorPublicRequestModel

    :param prompt_length: Length of the prompt in characters.
    :type prompt_length: int
    :param number_of_pages: Pages of content in PDF documents or URLs in the agent's knowledge base.
    :type number_of_pages: int
    :param rag_enabled: Whether RAG is enabled.
    :type rag_enabled: bool
    :param service_tier: Service tier to price against. Only affects models that offer the tier; others fall back to their standard price., defaults to None
    :type service_tier: LlmServiceTier, optional
    """

    prompt_length: int = Field(description="Length of the prompt in characters.")
    number_of_pages: int = Field(
        description="Pages of content in PDF documents or URLs in the agent's knowledge base."
    )
    rag_enabled: bool = Field(description="Whether RAG is enabled.")
    service_tier: Optional[LlmServiceTier] = Field(
        default=None,
        description="Service tier to price against. Only affects models that offer the tier; others fall back to their standard price.",
    )
