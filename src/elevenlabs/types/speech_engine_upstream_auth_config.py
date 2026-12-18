from __future__ import annotations
from typing import List
from pydantic import Field
from typing import Optional
from typing import Any
from typing import Union
from .utils.base_model import BaseModel
from .speech_engine_public_jwk import SpeechEnginePublicJwk


class SpeechEngineUpstreamAuthConfig(BaseModel):
    """Public verification metadata for authenticating inbound Speech Engine connections from ElevenLabs.

    :param issuer: Expected JWT `iss` claim for `X-ElevenLabs-Speech-Engine-Signature` tokens minted by this stack for the workspace., defaults to None
    :type issuer: str, optional
    :param keys: Active ML-DSA-44 public JWKs (RFC 9964 `kty: AKP`) used to verify the ML-DSA-44 JWT carried in the `X-ElevenLabs-Speech-Engine-Signature` header on inbound Speech Engine WebSocket connections., defaults to None
    :type keys: List[SpeechEnginePublicJwk], optional
    """

    issuer: Optional[str] = Field(
        default=None,
        description="Expected JWT `iss` claim for `X-ElevenLabs-Speech-Engine-Signature` tokens minted by this stack for the workspace.",
    )
    keys: Optional[List[SpeechEnginePublicJwk]] = Field(
        default=None,
        description="Active ML-DSA-44 public JWKs (RFC 9964 `kty: AKP`) used to verify the ML-DSA-44 JWT carried in the `X-ElevenLabs-Speech-Engine-Signature` header on inbound Speech Engine WebSocket connections.",
    )
