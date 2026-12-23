from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel

UpdateMtlsAuthRequestAuthType = typing.Union[typing.Literal["mtls"], typing.Any]


class UpdateMtlsAuthRequest(BaseModel):
    """UpdateMtlsAuthRequest

    :param auth_type: auth_type, defaults to None
    :type auth_type: UpdateMtlsAuthRequestAuthType, optional
    :param provider: provider, defaults to None
    :type provider: str, optional
    :param client_certificate: client_certificate, defaults to None
    :type client_certificate: str, optional
    :param client_key: client_key, defaults to None
    :type client_key: str, optional
    :param ca_certificate: ca_certificate, defaults to None
    :type ca_certificate: str, optional
    :param key_passphrase: key_passphrase, defaults to None
    :type key_passphrase: str, optional
    """

    auth_type: Optional[UpdateMtlsAuthRequestAuthType] = Field(default=None)
    provider: Optional[str] = Field(default=None)
    client_certificate: Optional[str] = Field(default=None)
    client_key: Optional[str] = Field(default=None)
    ca_certificate: Optional[str] = Field(default=None)
    key_passphrase: Optional[str] = Field(default=None)
