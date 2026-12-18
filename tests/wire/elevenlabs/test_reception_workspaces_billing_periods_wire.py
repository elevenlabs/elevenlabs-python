import json
from urllib.parse import parse_qs, urlparse

import pytest
import requests

import elevenlabs.net.request_chain.handlers.http_handler as http_handler_module
from elevenlabs.base_client import BaseElevenLabs

BASE_URL = "https://wire-test.example.com"

# Every request-shape test in this module, asserted against the collected count below. pytest
# silently skips a file or function whose name does not match its collection globs, so a green
# run proves nothing on its own -- this makes a dropped test fail the suite instead.
EXPECTED_REQUEST_TESTS = 2


class CapturedRequest:
    """A single outbound request, as the SDK actually serialized it for `requests`."""

    def __init__(self, method, url, kwargs):
        self.method = method
        self.url = url
        self.headers = kwargs.get("headers") or {}
        self.json_body = kwargs.get("json")
        self.data = kwargs.get("data")

    @property
    def path(self):
        return urlparse(self.url).path

    @property
    def query(self):
        return parse_qs(urlparse(self.url).query)

    @property
    def cookie_header(self):
        return self.headers.get("Cookie", "")


class _Transport:
    """Stands in for `requests.request`, recording the call and returning a canned response."""

    def __init__(self, status, body, media_type):
        self._status = status
        self._body = body
        self._media_type = media_type
        self.captured = []

    def __call__(self, method, url, **kwargs):
        self.captured.append(CapturedRequest(method, url, kwargs))
        response = requests.Response()
        response.status_code = self._status
        response.url = url
        response.headers["Content-Type"] = self._media_type
        response._content = (
            json.dumps(self._body).encode("utf-8") if self._body is not None else b""
        )
        return response


@pytest.fixture
def transport(monkeypatch):
    def _install(status, body, media_type="application/json"):
        stub = _Transport(status, body, media_type)
        monkeypatch.setattr(http_handler_module.requests, "request", stub)
        return stub

    return _install


def test_collects_every_generated_request_test(request):
    """
    Guards against pytest silently dropping a generated test from this module.

    Counts what pytest actually COLLECTED from this file, via the session, rather than what the
    module defines: scanning `globals()` would still pass if `python_functions` stopped matching
    these names, since the functions would remain defined either way.
    """
    collected = [
        item
        for item in request.session.items
        if item.nodeid.startswith(
            f"{request.node.fspath.relto(request.config.rootdir)}::"
        )
        and item.name.endswith("_sends_real_wire_request")
    ]
    assert len(collected) == EXPECTED_REQUEST_TESTS


def test_list_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "workspaces": [
                {
                    "workspace_id": "test-value",
                    "business_name": "test-value",
                    "metadata": {"key": "test-value"},
                    "periods": [
                        {
                            "billing_cycle_id": "test-value",
                            "billing_period": "monthly_period",
                            "start_unix": 1,
                            "end_unix": 1,
                            "closed_by": "new_subscription",
                            "tier": {
                                "tier_id": "test-value",
                                "tier_name": "test-value",
                                "credits": 1,
                                "channel_pools": [
                                    {"channels": ["phone"], "included_units": 1}
                                ],
                            },
                            "counters": {
                                "credits_used": 1,
                                "overage_credits": 1,
                                "channel_pools": [
                                    {"channels": ["phone"], "units_used": 1}
                                ],
                            },
                        }
                    ],
                }
            ],
            "next_cursor": "test-value",
            "has_more": True,
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).reception.workspaces.billing_periods

    result = service.list(
        periods=1, ended_after_unix=0, cursor="test-value", page_size=1
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/reception/reseller/workspaces/billing-periods"
    assert captured.query.get("periods") == ["1"]
    assert captured.query.get("ended_after_unix") == ["0"]
    assert captured.query.get("cursor") == ["test-value"]
    assert captured.query.get("page_size") == ["1"]
    assert result is not None


def test_get_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "workspace_id": "test-value",
            "business_name": "test-value",
            "metadata": {"key": "test-value"},
            "periods": [
                {
                    "billing_cycle_id": "test-value",
                    "billing_period": "monthly_period",
                    "start_unix": 1,
                    "end_unix": 1,
                    "closed_by": "new_subscription",
                    "tier": {
                        "tier_id": "test-value",
                        "tier_name": "test-value",
                        "credits": 1,
                        "channel_pools": [{"channels": ["phone"], "included_units": 1}],
                    },
                    "counters": {
                        "credits_used": 1,
                        "overage_credits": 1,
                        "channel_pools": [{"channels": ["phone"], "units_used": 1}],
                    },
                }
            ],
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).reception.workspaces.billing_periods

    result = service.get(workspace_id="test-value", periods=1, ended_after_unix=0)

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert (
        captured.path == "/v1/reception/reseller/workspaces/test-value/billing-periods"
    )
    assert captured.query.get("periods") == ["1"]
    assert captured.query.get("ended_after_unix") == ["0"]
    assert result is not None
