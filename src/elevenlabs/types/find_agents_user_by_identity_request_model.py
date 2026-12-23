from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class FindAgentsUserByIdentityRequestModel(BaseModel):
    """FindAgentsUserByIdentityRequestModel

    :param namespace: Namespace of the identity, e.g. `external` for the `user_id` a conversation initiation webhook or API request gave, or `email`., defaults to None
    :type namespace: str, optional
    :param value: Value of the identity.
    :type value: str
    """

    namespace: Optional[str] = Field(
        default=None,
        description="Namespace of the identity, e.g. `external` for the `user_id` a conversation initiation webhook or API request gave, or `email`.",
    )
    value: str = Field(description="Value of the identity.")
