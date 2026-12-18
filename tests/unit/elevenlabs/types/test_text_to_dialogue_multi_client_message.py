from elevenlabs.types.text_to_dialogue_multi_client_message import (
    TextToDialogueMultiClientMessage,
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
        "inputs": [{"text": "test-value", "voice_id": "test-value", "new_turn": True}],
        "flush": True,
        "close_socket": True,
        "keep_alive": True,
        "xi_api_key": "test-value",
        "authorization": "test-value",
        "single_use_token": "test-value",
        "voices": ["test-value"],
        "voice_settings": {"stability": 0, "similarity": 0, "clone_strength": 0},
        "pronunciation_dictionary_locators": [
            {"pronunciation_dictionary_id": "test-value", "version_id": "test-value"}
        ],
        "context_id": "test-value",
        "close_context": True,
    }
    instance = TextToDialogueMultiClientMessage.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
