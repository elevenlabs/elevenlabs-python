from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel


class BodySmbResellerRevokeWorkspaceInvite(BaseModel):
    """BodySmbResellerRevokeWorkspaceInvite

    :param email: Email address the invite was sent to.
    :type email: str
    """

    email: str = Field(description="Email address the invite was sent to.")
