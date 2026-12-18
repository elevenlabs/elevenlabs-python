from __future__ import annotations
import typing
from pydantic import Field
from typing import Optional
from typing import Any
from .utils.base_model import BaseModel

SpeechEnginePublicJwkKty = typing.Union[typing.Literal["AKP"], typing.Any]

SpeechEnginePublicJwkAlg = typing.Union[typing.Literal["ML-DSA-44"], typing.Any]

SpeechEnginePublicJwkUse = typing.Union[typing.Literal["sig"], typing.Any]


class SpeechEnginePublicJwk(BaseModel):
    """RFC 9964 public AKP JWK for verifying upstream Speech Engine ML-DSA-44 JWTs.

    :param kid: Key identifier matching the JWT header `kid`.
    :type kid: str
    :param kty: JSON Web Key type (RFC 9964 Algorithm Key Pair)., defaults to None
    :type kty: SpeechEnginePublicJwkKty, optional
    :param alg: JWT signing algorithm (NIST FIPS 204 / RFC 9964)., defaults to None
    :type alg: SpeechEnginePublicJwkAlg, optional
    :param use: Public key use., defaults to None
    :type use: SpeechEnginePublicJwkUse, optional
    :param pub: Base64url-encoded 1,312-byte ML-DSA-44 public key (NIST FIPS 204 / RFC 9964).
    :type pub: str
    """

    kid: str = Field(description="Key identifier matching the JWT header `kid`.")
    kty: Optional[SpeechEnginePublicJwkKty] = Field(
        default=None, description="JSON Web Key type (RFC 9964 Algorithm Key Pair)."
    )
    alg: Optional[SpeechEnginePublicJwkAlg] = Field(
        default=None, description="JWT signing algorithm (NIST FIPS 204 / RFC 9964)."
    )
    use: Optional[SpeechEnginePublicJwkUse] = Field(
        default=None, description="Public key use."
    )
    pub: str = Field(
        description="Base64url-encoded 1,312-byte ML-DSA-44 public key (NIST FIPS 204 / RFC 9964)."
    )
