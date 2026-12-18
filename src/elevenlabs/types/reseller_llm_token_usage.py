from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .llm_charge_type import LlmChargeType
from .llm import Llm


class ResellerLlmTokenUsage(BaseModel):
    """ResellerLlmTokenUsage

    :param charge_type: charge_type
    :type charge_type: LlmChargeType
    :param model: The LLM, as on your usage invoice; null for resellers not billed per model.
    :type model: Llm
    :param quantity: Tokens.
    :type quantity: float
    """

    charge_type: LlmChargeType
    model: Llm = Field(
        description="The LLM, as on your usage invoice; null for resellers not billed per model."
    )
    quantity: float = Field(description="Tokens.")
