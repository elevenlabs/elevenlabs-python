from __future__ import annotations
import typing
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .auth_connection_dependencies import AuthConnectionDependencies
from .auth_connection_status import AuthConnectionStatus

OAuth2PasswordGrantResponseAuthType = typing.Union[
    typing.Literal["oauth2_password_grant"], typing.Any
]


class OAuth2PasswordGrantResponse(BaseModel):
    """Response model for integration-managed OAuth2 password-grant auth connections

    :param name: name
    :type name: str
    :param auth_type: auth_type, defaults to None
    :type auth_type: OAuth2PasswordGrantResponseAuthType, optional
    :param provider: provider
    :type provider: str
    :param token_url: token_url
    :type token_url: str
    :param username: username
    :type username: str
    :param credential_id: The integration credential whose registered app is the OAuth client
    :type credential_id: str
    :param scopes: scopes, defaults to None
    :type scopes: List[str], optional
    :param id: id
    :type id: str
    :param used_by: used_by, defaults to None
    :type used_by: AuthConnectionDependencies, optional
    :param status: Single status field shared by every auth type's stored credential. OAuth values (``REFRESH_FAILED``, ``REVOKED``) are written by the OAuth token-manager refresh path. ``CREDENTIAL_INVALID`` is written by the tool execution path when an upstream response matches a credential's ``failure_signatures`` entry (Bearer, Basic auth, etc.)., defaults to None
    :type status: AuthConnectionStatus, optional
    :param status_detail: status_detail, defaults to None
    :type status_detail: str, optional
    :param status_updated_at: status_updated_at, defaults to None
    :type status_updated_at: str, optional
    """

    name: str
    auth_type: Optional[OAuth2PasswordGrantResponseAuthType] = Field(default=None)
    provider: str
    token_url: str
    username: str
    credential_id: str = Field(
        description="The integration credential whose registered app is the OAuth client"
    )
    scopes: Optional[List[str]] = Field(default=None)
    id: str
    used_by: Optional[AuthConnectionDependencies] = Field(default=None)
    status: Optional[AuthConnectionStatus] = Field(
        default=None,
        description="Single status field shared by every auth type's stored credential. OAuth values (``REFRESH_FAILED``, ``REVOKED``) are written by the OAuth token-manager refresh path. ``CREDENTIAL_INVALID`` is written by the tool execution path when an upstream response matches a credential's ``failure_signatures`` entry (Bearer, Basic auth, etc.).",
    )
    status_detail: Optional[str] = Field(default=None)
    status_updated_at: Optional[str] = Field(default=None)
