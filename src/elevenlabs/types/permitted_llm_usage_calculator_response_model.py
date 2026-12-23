from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel
from .permitted_llm_usage_calculator_llm_response_model import (
    PermittedLlmUsageCalculatorLlmResponseModel,
)


class PermittedLlmUsageCalculatorResponseModel(BaseModel):
    """PermittedLlmUsageCalculatorResponseModel

    :param llm_prices: llm_prices
    :type llm_prices: List[PermittedLlmUsageCalculatorLlmResponseModel]
    """

    llm_prices: List[PermittedLlmUsageCalculatorLlmResponseModel]
