from __future__ import annotations
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .whats_app_call_permission_request_state import WhatsAppCallPermissionRequestState


class WhatsAppCallPermissionRequest(BaseModel):
    """WhatsAppCallPermissionRequest

    :param state: state
    :type state: WhatsAppCallPermissionRequestState
    :param requested_at_unix: requested_at_unix, defaults to None
    :type requested_at_unix: int, optional
    :param responded_at_unix: responded_at_unix, defaults to None
    :type responded_at_unix: int, optional
    :param permanent: permanent, defaults to None
    :type permanent: bool, optional
    :param granted_by_user_call: granted_by_user_call, defaults to None
    :type granted_by_user_call: bool, optional
    """

    state: WhatsAppCallPermissionRequestState
    requested_at_unix: Optional[int] = Field(default=None)
    responded_at_unix: Optional[int] = Field(default=None)
    permanent: Optional[bool] = Field(default=None)
    granted_by_user_call: Optional[bool] = Field(default=None)
