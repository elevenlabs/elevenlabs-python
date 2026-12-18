from elevenlabs.types.multichannel_speech_to_text_response_model import (
    MultichannelSpeechToTextResponseModel,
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
        "transcripts": [
            {
                "language_code": "test-value",
                "language_probability": 1,
                "text": "test-value",
                "words": [
                    {
                        "text": "test-value",
                        "start": 1,
                        "end": 1,
                        "type": "word",
                        "speaker_id": "test-value",
                        "logprob": 1,
                        "channel_index": 1,
                    }
                ],
                "channel_index": 1,
                "additional_formats": [
                    {
                        "requested_format": "test-value",
                        "file_extension": "test-value",
                        "content_type": "test-value",
                        "is_base64_encoded": True,
                        "content": "test-value",
                    }
                ],
                "transcription_id": "test-value",
                "entities": [
                    {
                        "text": "test-value",
                        "entity_type": "test-value",
                        "start_char": 1,
                        "end_char": 1,
                    }
                ],
                "audio_duration_secs": 1,
                "edited_transcript": {
                    "kind": "transcript",
                    "text": "test-value",
                    "edited_text": "test-value",
                },
                "speaker_names": {"key": "test-value"},
            }
        ],
        "transcription_id": "test-value",
        "audio_duration_secs": 1,
    }
    instance = MultichannelSpeechToTextResponseModel.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
