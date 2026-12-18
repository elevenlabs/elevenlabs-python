from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class FindAgentsUserByIdentityResponseModel(BaseModel):
    """FindAgentsUserByIdentityResponseModel

    :param user_id: ID of the end user the identity belongs to.
    :type user_id: str
    :param identity_id: ID of the identity.
    :type identity_id: str
    """

    user_id: str = Field(description="ID of the end user the identity belongs to.")
    identity_id: str = Field(description="ID of the identity.")
