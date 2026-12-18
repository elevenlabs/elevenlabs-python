from elevenlabs.types.transfer_to_number_result_sip_success_model import (
    TransferToNumberResultSipSuccessModel,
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
        "result_type": "transfer_to_number_sip_success",
        "status": "success",
        "transfer_number": "test-value",
        "reason": "test-value",
        "note": "test-value",
        "conference_transfer_sip_call_id": "test-value",
    }
    instance = TransferToNumberResultSipSuccessModel.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
