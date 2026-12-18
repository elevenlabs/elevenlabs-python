from elevenlabs.types.voice_verification_response import VoiceVerificationResponse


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
        "requires_verification": True,
        "is_verified": True,
        "verification_failures": ["test-value"],
        "verification_attempts_count": 1,
        "language": "test-value",
        "verification_attempts": [
            {
                "text": "test-value",
                "date_unix": 1,
                "accepted": True,
                "similarity": 1,
                "levenshtein_distance": 1,
                "recording": {
                    "recording_id": "test-value",
                    "mime_type": "test-value",
                    "size_bytes": 1,
                    "upload_date_unix": 1,
                    "transcription": "test-value",
                },
            }
        ],
    }
    instance = VoiceVerificationResponse.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
