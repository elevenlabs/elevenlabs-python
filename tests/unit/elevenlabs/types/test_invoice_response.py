from elevenlabs.types.invoice_response import InvoiceResponse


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
        "amount_due_cents": 1,
        "subtotal_cents": 1,
        "tax_cents": 1,
        "discount_percent_off": 1,
        "discount_amount_off": 1,
        "discounts": [{"discount_percent_off": 1, "discount_amount_off": 1}],
        "next_payment_attempt_unix": 1,
        "payment_intent_status": "canceled",
        "payment_intent_statusses": ["canceled"],
    }
    instance = InvoiceResponse.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
