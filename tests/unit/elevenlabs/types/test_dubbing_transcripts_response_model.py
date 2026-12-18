from elevenlabs.types.dubbing_transcripts_response_model import (
    DubbingTranscriptsResponseModel,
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
        "transcript_format": "srt",
        "srt": "test-value",
        "webvtt": "test-value",
        "json": {
            "language": "test-value",
            "utterances": [
                {
                    "text": "test-value",
                    "speaker_id": "test-value",
                    "start_s": 1,
                    "end_s": 1,
                }
            ],
        },
    }
    instance = DubbingTranscriptsResponseModel.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
