from elevenlabs.types.get_speech_history_response import GetSpeechHistoryResponse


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
        "history": [
            {
                "history_item_id": "test-value",
                "request_id": "test-value",
                "voice_id": "test-value",
                "model_id": "test-value",
                "voice_name": "test-value",
                "voice_category": "premade",
                "text": "test-value",
                "date_unix": 1,
                "character_count_change_from": 1,
                "character_count_change_to": 1,
                "content_type": "test-value",
                "state": {},
                "settings": {"key": {}},
                "share_link_id": "test-value",
                "source": "TTS",
                "alignments": {
                    "alignment": {
                        "characters": ["test-value"],
                        "character_start_times_seconds": [1],
                        "character_end_times_seconds": [1],
                    },
                    "normalized_alignment": {
                        "characters": ["test-value"],
                        "character_start_times_seconds": [1],
                        "character_end_times_seconds": [1],
                    },
                },
                "dialogue": [
                    {
                        "text": "test-value",
                        "voice_id": "test-value",
                        "voice_name": "test-value",
                    }
                ],
                "output_format": "test-value",
            }
        ],
        "last_history_item_id": "test-value",
        "has_more": True,
        "scanned_until": 1,
    }
    instance = GetSpeechHistoryResponse.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
