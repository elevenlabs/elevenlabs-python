"""Streaming text-to-speech with automatic reconnection example.

This example demonstrates how to implement a resilient streaming TTS client
that automatically reconnects when the connection drops mid-stream.

The ElevenLabs API may occasionally close streaming connections due to
network issues, server restarts, or idle timeouts. A robust production
client should handle these gracefully rather than failing the whole request.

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


def generate_stream_with_reconnect(
    client: ElevenLabs,
    text: str,
    voice_id: str,
    model_id: str = "eleven_monolingual_v1",
    max_retries: int = 3,
    retry_delay: float = 2.0,
) -> Iterator[bytes]:
    """Yield audio chunks, transparently reconnecting on failure.

    Args:
        client: An ElevenLabs API client instance.
        text: The text to synthesize.
        voice_id: The voice to use.
        model_id: The model to use.
        max_retries: How many times to retry after a disconnect.
        retry_delay: Seconds to wait between retries.

    Yields:
        Raw PCM audio bytes produced by the streaming endpoint.

    Raises:
        RuntimeError: If all retries are exhausted.
    """
    last_exception: Optional[Exception] = None

    for attempt in range(1, max_retries + 1):
        try:
            print(f"[streaming_reconnect] attempt {attempt}/{max_retries}")
            audio_stream = client.text_to_speech.convert_as_stream(
                text=text,
                voice_id=voice_id,
                model_id=model_id,
            )
            for chunk in audio_stream:
                yield chunk
            print("[streaming_reconnect] stream completed successfully")
            return
        except Exception as exc:  # noqa: BLE001 — reconnect covers all transient errors
            last_exception = exc
            print(
                f"[streaming_reconnect] attempt {attempt} failed: {exc!r}. "
                f"Retrying in {retry_delay}s..."
            )
            if attempt < max_retries:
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
        "automatic reconnection. If the network drops mid-stream, the client "
        "will transparently retry instead of failing the whole request."
    )

    output_path = "output_reconnect_demo.mp3"
    with open(output_path, "wb") as f:
        for chunk in generate_stream_with_reconnect(client, text, voice_id):
            f.write(chunk)

    print(f"Saved audio to {output_path}")


if __name__ == "__main__":
    main()
