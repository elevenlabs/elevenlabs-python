"""ML-DSA-44 verification of the Speech Engine upstream signature header."""

import base64
import binascii
import functools
import json
import math
import os
import re
import time
import typing

SIGNATURE_HEADER = "x-elevenlabs-speech-engine-signature"
LEGACY_HEADER = "x-elevenlabs-speech-engine-authorization"
UPSTREAM_AUTH_ENV = "ELEVENLABS_SPEECH_ENGINE_UPSTREAM_AUTH"
WS_URL_ENV = "ELEVENLABS_SPEECH_ENGINE_WS_URL"

AUTH_SCHEME_MLDSA = "ml-dsa-44"
AUTH_SCHEME_HS256 = "hs256"
AUTH_SCHEME_NONE = "none"

_ALG = "ML-DSA-44"
_PUBLIC_KEY_BYTES = 1312
_SIGNATURE_BYTES = 2420
_LEEWAY_SECONDS = 60
_ISSUER_WORKSPACE = re.compile(r"^[a-z][a-z0-9+.-]*://[^/?#]+(?:/[^?#]*)?/v1/oidc/workspaces/([^/?#]+)$")


class UpstreamAuth:
    """Issuer and ML-DSA-44 public keys that ElevenLabs signs one workspace's Speech Engine connections with."""

    def __init__(self, issuer: str, workspace_id: str, keys: typing.Dict[str, typing.Any]) -> None:
        self.issuer = issuer
        self.workspace_id = workspace_id
        self.keys = keys

    def require_keys(self) -> None:
        """Load every key now; RuntimeError where ML-DSA-44 is unavailable (Python 3.8, old cryptography)."""
        for kid, key in list(self.keys.items()):
            if isinstance(key, bytes):
                self.keys[kid] = _load_public_key(key, kid)

    @classmethod
    def parse(cls, value: typing.Any) -> typing.Optional["UpstreamAuth"]:
        """Parse ``upstream_auth`` as the API returns it (dict, model or JSON); None if it has no issuer or keys."""
        data = _to_plain(value)
        if not isinstance(data, dict):
            raise ValueError("upstream_auth must be an object with 'issuer' and 'keys'")
        issuer = data.get("issuer")
        raw_keys = data.get("keys") or []
        if not isinstance(raw_keys, list):
            raise ValueError("upstream_auth.keys must be a list")
        if issuer is None:
            return None
        if not isinstance(issuer, str):
            raise ValueError("upstream_auth.issuer must be a string")
        match = _ISSUER_WORKSPACE.match(issuer)
        if match is None:
            raise ValueError("upstream_auth.issuer must end with /v1/oidc/workspaces/<workspace_id>")
        keys = {}  # type: typing.Dict[str, typing.Any]
        for jwk in raw_keys:
            jwk = _to_plain(jwk)
            if not isinstance(jwk, dict):
                raise ValueError("upstream_auth.keys must contain objects")
            # Other algorithms may be added later; this version verifies ML-DSA-44 only.
            # use is optional; a typed model dumps an unset one as None.
            if jwk.get("alg") != _ALG or jwk.get("kty") != "AKP" or (jwk.get("use") or "sig") != "sig":
                continue
            kid, pub = jwk.get("kid"), jwk.get("pub")
            if not isinstance(kid, str) or not kid or not isinstance(pub, str):
                raise ValueError("upstream_auth key needs string 'kid' and 'pub'")
            try:
                pub_bytes = _b64url_decode(pub)
            except ValueError:
                raise ValueError(f"upstream_auth key {kid}: 'pub' is not base64url") from None
            if len(pub_bytes) != _PUBLIC_KEY_BYTES:
                raise ValueError(f"upstream_auth key {kid}: not an ML-DSA-44 public key")
            try:
                keys[kid] = _load_public_key(pub_bytes, kid)
            except RuntimeError:
                # No ML-DSA-44 here: fail only when a signature has to be verified.
                keys[kid] = pub_bytes
        if not keys:
            return None
        return cls(issuer, match.group(1), keys)


def upstream_auth_from_env() -> typing.Optional[UpstreamAuth]:
    """Pinned keys from ``ELEVENLABS_SPEECH_ENGINE_UPSTREAM_AUTH``, or None when unset."""
    raw = os.environ.get(UPSTREAM_AUTH_ENV)
    if not raw:
        return None
    try:
        parsed = UpstreamAuth.parse(raw)
    except ValueError as e:
        raise ValueError(f"{UPSTREAM_AUTH_ENV}: {e}") from None
    if parsed is None:
        raise ValueError(f"{UPSTREAM_AUTH_ENV} has no issuer or no ML-DSA-44 key")
    return parsed


def pinned_upstream_auth(value: typing.Any) -> typing.Optional[UpstreamAuth]:
    """Resolve pinned keys: the argument, else the env var; None when neither is set."""
    if value is None:
        return upstream_auth_from_env()
    if isinstance(value, UpstreamAuth):
        return value
    parsed = UpstreamAuth.parse(value)
    if parsed is None:
        raise ValueError("upstream_auth has no issuer or no ML-DSA-44 key")
    return parsed


def verify_speech_engine_signature(
    value: str,
    upstream_auth: typing.Any,
    *,
    ws_url: str,
    speech_engine_id: typing.Optional[str] = None,
) -> typing.Dict[str, typing.Any]:
    """Verify an ``X-ElevenLabs-Speech-Engine-Signature`` value and return its claims; raises ValueError.

    ``ws_url`` is the engine's configured WebSocket URL, which the token's audience must match.
    """
    if not isinstance(ws_url, str) or not ws_url:
        raise ValueError("ws_url is required: the token's audience must match the engine's WebSocket URL")
    auth = upstream_auth if isinstance(upstream_auth, UpstreamAuth) else pinned_upstream_auth(upstream_auth)
    if auth is None:
        raise ValueError("no upstream_auth keys to verify with")
    auth.require_keys()

    token = value.strip()
    if token[:7].lower() == "bearer ":
        token = token[7:].strip()
    parts = token.split(".")
    if len(parts) != 3:
        raise ValueError("Invalid JWT: expected 3 parts")
    header_b64, payload_b64, signature_b64 = parts

    header = _decode_json(header_b64, "header")
    if header.get("alg") != _ALG:
        raise ValueError(f"Invalid JWT: expected alg {_ALG}")
    if "crit" in header:
        raise ValueError("Invalid JWT: unsupported crit header")
    kid = header.get("kid")
    if not isinstance(kid, str) or kid not in auth.keys:
        raise ValueError("Invalid JWT: unknown kid")

    signature = _b64url_decode(signature_b64)
    if len(signature) != _SIGNATURE_BYTES:
        raise ValueError("Invalid JWT: bad signature length")
    from cryptography.exceptions import InvalidSignature  # type: ignore[import-not-found, unused-ignore]

    try:
        auth.keys[kid].verify(signature, f"{header_b64}.{payload_b64}".encode("ascii"))
    except InvalidSignature:
        raise ValueError("Invalid JWT: signature mismatch") from None

    claims = _decode_json(payload_b64, "payload")
    if claims.get("iss") != auth.issuer:
        raise ValueError("Invalid JWT: issuer mismatch")
    if claims.get("workspace_id") != auth.workspace_id:
        raise ValueError("Invalid JWT: workspace mismatch")
    sub = claims.get("sub")
    if not isinstance(sub, str) or claims.get("speech_engine_id") != sub:
        raise ValueError("Invalid JWT: sub and speech_engine_id must match")
    if speech_engine_id is not None and sub != speech_engine_id:
        raise ValueError("Invalid JWT: speech engine mismatch")
    aud = claims.get("aud")
    if not (aud == ws_url or (isinstance(aud, list) and ws_url in aud)):
        raise ValueError("Invalid JWT: audience mismatch")

    now = time.time()
    exp, iat = claims.get("exp"), claims.get("iat")
    if not _is_number(exp):
        raise ValueError("Invalid JWT: missing exp claim")
    if not _is_number(iat):
        raise ValueError("Invalid JWT: missing iat claim")
    if typing.cast(float, exp) + _LEEWAY_SECONDS < now:
        raise ValueError("Invalid JWT: token has expired")
    if typing.cast(float, iat) - _LEEWAY_SECONDS > now:
        raise ValueError("Invalid JWT: iat is in the future")
    nbf = claims.get("nbf")
    if nbf is not None and (not _is_number(nbf) or nbf - _LEEWAY_SECONDS > now):
        raise ValueError("Invalid JWT: not yet valid")
    return claims


def header_value(headers: typing.Any, name: str) -> typing.Optional[str]:
    """One header's value, case-insensitively; ValueError if it is repeated."""
    try:
        raw = headers.get(name)
        if isinstance(headers, typing.Mapping):
            # Compare key names only: reading every value would trip over unrelated repeated headers
            # (websockets raises MultipleValuesError on read). A plain dict can hold several casings.
            keys = [k for k in headers.keys() if isinstance(k, str) and k.lower() == name]
            if len(keys) > 1:
                raise ValueError(f"repeated {name} header")
            if raw is None and keys:
                raw = headers[keys[0]]
    except LookupError:  # websockets' MultipleValuesError
        raise ValueError(f"repeated {name} header") from None
    if isinstance(raw, (list, tuple)):
        if len(raw) > 1:
            raise ValueError(f"repeated {name} header")
        raw = raw[0] if raw else None
    if raw is not None and not isinstance(raw, str):
        raise ValueError(f"{name} header is not a string")
    return raw or None


@functools.lru_cache(maxsize=None)
def mldsa_available() -> bool:
    """Whether this Python and cryptography build can verify ML-DSA-44 (not on Python 3.8); probed once."""
    try:
        _load_public_key(bytes(_PUBLIC_KEY_BYTES), "probe")
    except RuntimeError:
        return False
    return True


def _load_public_key(pub_bytes: bytes, kid: str) -> typing.Any:
    try:
        from cryptography.hazmat.primitives.asymmetric import mldsa  # type: ignore[import-not-found, unused-ignore]
    except ImportError:
        raise RuntimeError(
            "Speech Engine signature verification needs ML-DSA-44: Python 3.9+ and cryptography>=48"
        ) from None
    from cryptography.exceptions import UnsupportedAlgorithm  # type: ignore[import-not-found, unused-ignore]

    try:
        return mldsa.MLDSA44PublicKey.from_public_bytes(pub_bytes)
    except UnsupportedAlgorithm:
        raise RuntimeError(
            "this cryptography build has no ML-DSA-44 (it needs OpenSSL 3.5+ or AWS-LC); "
            "install the official cryptography wheel"
        ) from None
    except ValueError:
        raise ValueError(f"upstream_auth key {kid}: invalid ML-DSA-44 public key") from None


def _to_plain(value: typing.Any) -> typing.Any:
    if isinstance(value, (str, bytes)):
        try:
            return json.loads(value)
        except ValueError:
            raise ValueError("upstream_auth is not valid JSON") from None
    if hasattr(value, "model_dump"):
        return value.model_dump()
    if hasattr(value, "dict") and not isinstance(value, dict):
        return value.dict()
    return value


def _is_number(value: typing.Any) -> bool:
    # json.loads accepts NaN and Infinity; a NaN exp would never expire.
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)


def _decode_json(segment: str, what: str) -> typing.Dict[str, typing.Any]:
    try:
        decoded = json.loads(_b64url_decode(segment))
    except ValueError:
        raise ValueError(f"Invalid JWT: malformed {what}") from None
    if not isinstance(decoded, dict):
        raise ValueError(f"Invalid JWT: {what} is not an object")
    return decoded


def _b64url_decode(data: str) -> bytes:
    """Strict unpadded base64url, as xi encodes it."""
    if not data or not re.fullmatch(r"[A-Za-z0-9_-]+", data) or len(data) % 4 == 1:
        raise ValueError("Invalid JWT: bad base64url")
    try:
        decoded = base64.urlsafe_b64decode(data + "=" * (-len(data) % 4))
    except (binascii.Error, ValueError):
        raise ValueError("Invalid JWT: bad base64url") from None
    if base64.urlsafe_b64encode(decoded).rstrip(b"=").decode("ascii") != data:
        raise ValueError("Invalid JWT: non-canonical base64url")
    return decoded
