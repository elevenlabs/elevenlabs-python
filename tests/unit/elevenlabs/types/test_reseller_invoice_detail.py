from elevenlabs.types.reseller_invoice_detail import ResellerInvoiceDetail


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
        "invoice_id": "test-value",
        "workspace_id": "test-value",
        "workspace_name": "test-value",
        "status": "paid",
        "amount_cents": 1,
        "currency": "test-value",
        "created_unix": 1,
        "paid_unix": 1,
        "pay_url": "test-value",
        "pdf_url": "test-value",
        "lines": [
            {
                "kind": "plan",
                "description": "test-value",
                "quantity": 1,
                "amount_cents": 1,
                "period_start_unix": 1,
                "period_end_unix": 1,
            }
        ],
    }
    instance = ResellerInvoiceDetail.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
