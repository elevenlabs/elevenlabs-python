from elevenlabs.types.committed_transcript_with_timestamps import (
    CommittedTranscriptWithTimestamps,
)


def _decode_bytes(value):
    """
    Recursively decodes `bytes` back to `str`, so a binary field's round-trip compares equal to
    the wire-shaped `str` it was validated from: pydantic coerces a `str` input into `bytes` for a
    `bytes`-typed field, and `model_dump_original` returns it as `bytes`, not the original `str`.
    """
    if isinstance(value, bytes):
        return value.decode("utf-8")
    if isinstance(value, dict):
        return {key: _decode_bytes(item) for key, item in value.items()}
    if isinstance(value, list):
        return [_decode_bytes(item) for item in value]
    return value


def test_fully_populated_round_trip():
    wire = {
        "message_type": "committed_transcript_with_timestamps",
        "channel_index": 1,
        "text": "test-value",
        "language_code": "test-value",
        "words": [
            {
                "text": "test-value",
                "start": 1,
                "end": 1,
                "type": "word",
                "speaker_id": "test-value",
                "logprob": 1,
                "characters": [{"text": "test-value", "start": 1, "end": 1}],
                "channel_index": 1,
            }
        ],
    }
    instance = CommittedTranscriptWithTimestamps.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
