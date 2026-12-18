from elevenlabs.types.o_tel_trace_payload import OTelTracePayload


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
        "resourceSpans": [
            {
                "resource": {
                    "attributes": [
                        {"key": "test-value", "value": {"key": "test-value"}}
                    ]
                },
                "scopeSpans": [
                    {
                        "scope": {"name": "test-value", "version": "test-value"},
                        "spans": [
                            {
                                "traceId": "test-value",
                                "spanId": "test-value",
                                "parentSpanId": "test-value",
                                "name": "test-value",
                                "kind": 1,
                                "startTimeUnixNano": "test-value",
                                "endTimeUnixNano": "test-value",
                                "attributes": [
                                    {
                                        "key": "test-value",
                                        "value": {"key": "test-value"},
                                    }
                                ],
                                "status": {"code": 1, "message": "test-value"},
                            }
                        ],
                    }
                ],
            }
        ]
    }
    instance = OTelTracePayload.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
