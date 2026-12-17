"""Streaming text-to-speech with automatic reconnection example.

This example demonstrates how to implement a resilient streaming TTS client
that reconnects when the connection drops *before* any audio has been emitted.

Important limitation: the streaming endpoint has no resume token. Once audio
chunks have been delivered, starting a new synthesis of the same ``text`` and
yielding its chunks would append a complete second rendering to the output.
The helper therefore only reconnects while zero chunks have been emitted, and
propagates mid-stream failures to the caller instead of duplicating audio.

Usage:
    Set your API key via the ELEVENLABS_API_KEY environment variable,
    then run:

        python examples/streaming_reconnect_example.py

Requirements:
    pip install elevenlabs
"""

from __future__ import annotations

import os
import time
from typing import Iterator, Optional

from elevenlabs.client import ElevenLabs

# Currently available default model. `eleven_monolingual_v1` was retired.
DEFAULT_MODEL_ID = "eleven_multilingual_v2"

try:
    import httpx

    # Recognise transport failures by exception type. httpx.ReadError and
    # httpx.WriteError have no "timeout"/"connect" substring in their class
    # names, so message/name matching would call a real disconnect permanent.
    _TRANSPORT_ERRORS: tuple[type[BaseException], ...] = (
        httpx.TimeoutException,
        httpx.NetworkError,
        httpx.ProtocolError,
        httpx.RemoteProtocolError,
        httpx.TransportError,
    )
except ImportError:  # pragma: no cover - httpx is an SDK dependency
    _TRANSPORT_ERRORS = ()


def _is_transient(exc: Exception) -> bool:
    """Return True only for connection-level, rate-limit or 5xx failures.

    Authentication, validation and missing-voice errors are permanent:
    retrying them only delays the failure and can duplicate a request.
    """
    status = getattr(exc, "status_code", None)
    if status is None:
        response = getattr(exc, "response", None)
        status = getattr(response, "status_code", None)
    if status is not None:
        return status == 429 or 500 <= status < 600

    if _TRANSPORT_ERRORS and isinstance(exc, _TRANSPORT_ERRORS):
        return True

    # Fallback for non-httpx transports (urllib3, requests).
    name = type(exc).__name__.lower()
    return any(
        key in name
        for key in ("timeout", "connect", "network", "transport", "remoteprotocol")
    )


def generate_stream_with_reconnect(
    client: ElevenLabs,
    text: str,
    voice_id: str,
    model_id: str = DEFAULT_MODEL_ID,
    max_retries: int = 3,
    retry_delay: float = 2.0,
) -> Iterator[bytes]:
    """Yield audio chunks, reconnecting only before the first chunk arrives.

    Args:
        client: An ElevenLabs API client instance.
        text: The text to synthesize.
        voice_id: The voice to use.
        model_id: The model to use. Defaults to ``DEFAULT_MODEL_ID``.
        max_retries: Reconnect attempts after the initial one.
        retry_delay: Seconds to wait between reconnects.

    Yields:
        Audio bytes produced by the streaming endpoint.

    Raises:
        Exception: The original exception for permanent failures, for
            mid-stream disconnects (no safe resume), or on exhaustion.
    """
    last_exception: Optional[Exception] = None

    for attempt in range(1, max_retries + 2):
        emitted = 0
        try:
            print(f"[streaming_reconnect] attempt {attempt}/{max_retries + 1}")
            audio_stream = client.text_to_speech.stream(
                text=text,
                voice_id=voice_id,
                model_id=model_id,
            )
            for chunk in audio_stream:
                emitted += 1
                yield chunk
            print("[streaming_reconnect] stream completed successfully")
            return
        except Exception as exc:
            last_exception = exc
            if emitted > 0:
                # Re-synthesizing would duplicate already-written audio.
                print(
                    f"[streaming_reconnect] disconnect after {emitted} chunks; "
                    "no resume token available, not replaying"
                )
                raise
            if not _is_transient(exc):
                print(f"[streaming_reconnect] permanent failure: {exc!r}")
                raise
            if attempt > max_retries:
                break
            print(
                f"[streaming_reconnect] attempt {attempt} failed: {exc!r}. "
                f"Retrying in {retry_delay}s..."
            )
            time.sleep(retry_delay)

    raise RuntimeError(
        f"Streaming failed after {max_retries} reconnect attempts"
    ) from last_exception


def main() -> None:
    api_key = os.environ.get("ELEVENLABS_API_KEY")
    if not api_key:
        raise SystemExit("Please set ELEVENLABS_API_KEY environment variable")

    client = ElevenLabs(api_key=api_key)

    # Replace with a real voice_id from your ElevenLabs dashboard.
    voice_id = "21m00Tcm4TlvDq8ikWAM"
    text = (
        "This is a demonstration of ElevenLabs streaming synthesis with "
        "automatic reconnection. If the network drops before the first audio "
        "chunk, the client reconnects instead of failing the whole request."
    )

    output_path = "output_reconnect_demo.mp3"
    with open(output_path, "wb") as f:
        for chunk in generate_stream_with_reconnect(client, text, voice_id):
            f.write(chunk)

    print(f"Saved audio to {output_path}")


if __name__ == "__main__":
    main()
