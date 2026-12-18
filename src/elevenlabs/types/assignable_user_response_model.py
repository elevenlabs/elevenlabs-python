from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class AssignableUserResponseModel(BaseModel):
    """AssignableUserResponseModel

    :param user_id: user_id
    :type user_id: str
    :param email: email
    :type email: str
    :param first_name: first_name
    :type first_name: str
    :param is_service_account: is_service_account
    :type is_service_account: bool
    :param has_access: Whether this workspace member currently has at least viewer access to the agent. Members without access are still returned so they can be surfaced (e.g. grayed out) and granted access before being assigned.
    :type has_access: bool
    """

    user_id: str
    email: str
    first_name: Optional[str]
    is_service_account: bool
    has_access: bool = Field(
        description="Whether this workspace member currently has at least viewer access to the agent. Members without access are still returned so they can be surfaced (e.g. grayed out) and granted access before being assigned."
    )
