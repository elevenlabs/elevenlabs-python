from elevenlabs.types.workspace_audit_logs_page_response import (
    WorkspaceAuditLogsPageResponse,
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
        "entries": [
            {
                "metadata": {"key": {}},
                "time": 1,
                "activity_id": 0,
                "activity_name": "test-value",
                "category_name": "test-value",
                "category_uid": 1,
                "class_name": "test-value",
                "class_uid": 1,
                "severity_id": 0,
                "status_id": 0,
                "actor": {
                    "user": {
                        "name": "test-value",
                        "uid": "test-value",
                        "type": "test-value",
                        "email_addr": "test-value",
                        "full_name": "test-value",
                        "domain": "test-value",
                    },
                    "app_name": "test-value",
                    "app_uid": "test-value",
                    "session": {"key": {}},
                },
                "device": {"ip": "test-value", "hostname": "test-value", "type_id": 1},
                "http_request": {
                    "http_method": "test-value",
                    "url": {
                        "url_string": "test-value",
                        "scheme": "test-value",
                        "hostname": "test-value",
                        "port": 1,
                        "path": "test-value",
                        "query_string": "test-value",
                    },
                    "user_agent": "test-value",
                    "x_forwarded_for": ["test-value"],
                },
                "message": "test-value",
                "unmapped": {"key": {}},
                "id": "test-value",
                "time_dt": "test-value",
                "type_uid": 1,
                "type_name": "test-value",
            }
        ],
        "has_more": True,
        "next_cursor": "test-value",
    }
    instance = WorkspaceAuditLogsPageResponse.model_validate_original(wire)
    assert _decode_bytes(instance.model_dump_original()) == wire
