from elevenlabs.types.streaming_audio_chunk_with_timestamps_and_voice_segments_response_model import (
    StreamingAudioChunkWithTimestampsAndVoiceSegmentsResponseModel,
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
        "audio_base64": "test-value",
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
        "voice_segments": [
            {
                "voice_id": "test-value",
                "start_time_seconds": 1,
                "end_time_seconds": 1,
                "character_start_index": 1,
                "character_end_index": 1,
                "dialogue_input_index": 1,
            }
        ],
    }
    instance = StreamingAudioChunkWithTimestampsAndVoiceSegmentsResponseModel.model_validate_original(
        wire
    )
    assert _decode_bytes(instance.model_dump_original()) == wire
