from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel


class EnvironmentResponse(BaseModel):
    """EnvironmentResponse

    :param name: Name of the environment, e.g. 'staging'.
    :type name: str
    :param updated_at_unix_secs: When the environment was created or one of its values last changed. Unset when neither is known., defaults to None
    :type updated_at_unix_secs: int, optional
    :param created_by_user_id: Unset for 'production' and when the creator is not known., defaults to None
    :type created_by_user_id: str, optional
    """

    name: str = Field(description="Name of the environment, e.g. 'staging'.")
    updated_at_unix_secs: Optional[int] = Field(
        default=None,
        description="When the environment was created or one of its values last changed. Unset when neither is known.",
    )
    created_by_user_id: Optional[str] = Field(
        default=None,
        description="Unset for 'production' and when the creator is not known.",
    )
