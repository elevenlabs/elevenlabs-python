from __future__ import annotations
import typing
from typing import Union
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Annotated
from pydantic import TypeAdapter
from .utils.base_model import BaseModel

UsageLimitOne = typing.Union[typing.Literal["unlimited"], typing.Any]


# Union type for UpdateWorkspaceGroupUsageLimitRequestModelUsageLimit
# Pydantic will attempt to validate against each type in order
UpdateWorkspaceGroupUsageLimitRequestModelUsageLimit = Union[int, str]
# TypeAdapter for runtime validation of UpdateWorkspaceGroupUsageLimitRequestModelUsageLimit
# This allows validation of Union types which are not directly instantiable
from pydantic import TypeAdapter

UpdateWorkspaceGroupUsageLimitRequestModelUsageLimit_adapter: TypeAdapter[Any] = (
    TypeAdapter(UpdateWorkspaceGroupUsageLimitRequestModelUsageLimit)
)


class UpdateWorkspaceGroupUsageLimitRequestModel(BaseModel):
    """UpdateWorkspaceGroupUsageLimitRequestModel

    :param usage_limit: Monthly credit usage limit shared by the billing group. Use `unlimited` to remove the limit.
    :type usage_limit: UpdateWorkspaceGroupUsageLimitRequestModelUsageLimit
    """

    usage_limit: UpdateWorkspaceGroupUsageLimitRequestModelUsageLimit = Field(
        description="Monthly credit usage limit shared by the billing group. Use `unlimited` to remove the limit."
    )
