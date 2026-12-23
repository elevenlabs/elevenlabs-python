from __future__ import annotations
import typing
from typing import Union
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .utils.base_model import BaseModel

MetronomeUsageColumnFilterColumn = typing.Union[
    typing.Literal[
        "model",
        "request_source",
        "fiat_charge_type",
        "fiat_currency",
        "user_id",
        "hashed_xi_api_key",
        "region",
        "reporting_workspace_id",
        "billing_group_id",
        "product_type",
        "surface",
        "actor",
    ],
    typing.Any,
]

MetronomeUsageColumnFilterOperation = typing.Union[
    typing.Literal["eq", "in", "neq", "not_in"], typing.Any
]

# Union type for MetronomeUsageColumnFilterValuesItem
# Pydantic will attempt to validate against each type in order
MetronomeUsageColumnFilterValuesItem = Union[str, int, float, str, bool]
# TypeAdapter for runtime validation of MetronomeUsageColumnFilterValuesItem
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

MetronomeUsageColumnFilterValuesItem_adapter: TypeAdapter[Any] = TypeAdapter(
    MetronomeUsageColumnFilterValuesItem
)


class MetronomeUsageColumnFilter(BaseModel):
    """MetronomeUsageColumnFilter

    :param column: column
    :type column: MetronomeUsageColumnFilterColumn
    :param operation: operation
    :type operation: MetronomeUsageColumnFilterOperation
    :param values: values
    :type values: List[MetronomeUsageColumnFilterValuesItem]
    """

    column: MetronomeUsageColumnFilterColumn
    operation: MetronomeUsageColumnFilterOperation
    values: List[MetronomeUsageColumnFilterValuesItem]
