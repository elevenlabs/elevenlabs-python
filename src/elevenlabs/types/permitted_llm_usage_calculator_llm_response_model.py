from __future__ import annotations
from typing import Union
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .utils.base_model import BaseModel
from .llm import Llm
from .withheld import Withheld

# Union type for PermittedLlmUsageCalculatorLlmResponseModelPricePerMinute
# Pydantic will attempt to validate against each type in order
PermittedLlmUsageCalculatorLlmResponseModelPricePerMinute = Union[float, Withheld]
# TypeAdapter for runtime validation of PermittedLlmUsageCalculatorLlmResponseModelPricePerMinute
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedLlmUsageCalculatorLlmResponseModelPricePerMinute_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedLlmUsageCalculatorLlmResponseModelPricePerMinute)
)


# Union type for PermittedLlmUsageCalculatorLlmResponseModelPricePerMessage
# Pydantic will attempt to validate against each type in order
PermittedLlmUsageCalculatorLlmResponseModelPricePerMessage = Union[float, Withheld]
# TypeAdapter for runtime validation of PermittedLlmUsageCalculatorLlmResponseModelPricePerMessage
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

PermittedLlmUsageCalculatorLlmResponseModelPricePerMessage_adapter: TypeAdapter[Any] = (
    TypeAdapter(PermittedLlmUsageCalculatorLlmResponseModelPricePerMessage)
)


class PermittedLlmUsageCalculatorLlmResponseModel(BaseModel):
    """PermittedLlmUsageCalculatorLlmResponseModel

    :param llm: llm
    :type llm: Llm
    :param price_per_minute: price_per_minute
    :type price_per_minute: PermittedLlmUsageCalculatorLlmResponseModelPricePerMinute
    :param price_per_message: price_per_message
    :type price_per_message: PermittedLlmUsageCalculatorLlmResponseModelPricePerMessage
    """

    llm: Llm
    price_per_minute: PermittedLlmUsageCalculatorLlmResponseModelPricePerMinute
    price_per_message: PermittedLlmUsageCalculatorLlmResponseModelPricePerMessage
