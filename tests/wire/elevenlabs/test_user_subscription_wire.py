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
EXPECTED_REQUEST_TESTS = 1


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


def test_get_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "tier": "test-value",
            "character_count": 1,
            "character_limit": 1,
            "max_character_limit_extension": 1,
            "max_credit_limit_extension": 1,
            "can_extend_character_limit": True,
            "allowed_to_extend_character_limit": True,
            "next_character_count_reset_unix": 1,
            "voice_slots_used": 1,
            "professional_voice_slots_used": 1,
            "professional_voice_slots_used_in_workspace": 1,
            "voice_limit": 1,
            "max_voice_add_edits": 1,
            "voice_add_edit_counter": 1,
            "professional_voice_limit": 1,
            "can_extend_voice_limit": True,
            "can_use_instant_voice_cloning": True,
            "can_use_professional_voice_cloning": True,
            "currency": "usd",
            "current_overage": {"amount": "test-value", "currency": "usd"},
            "status": "trialing",
            "billing_period": "monthly_period",
            "character_refresh_period": "monthly_period",
            "next_invoice": {
                "amount_due_cents": 1,
                "subtotal_cents": 1,
                "tax_cents": 1,
                "discount_percent_off": 1,
                "discount_amount_off": 1,
                "discounts": [{"discount_percent_off": 1, "discount_amount_off": 1}],
                "next_payment_attempt_unix": 1,
                "payment_intent_status": "canceled",
                "payment_intent_statusses": ["canceled"],
            },
            "open_invoices": [
                {
                    "amount_due_cents": 1,
                    "subtotal_cents": 1,
                    "tax_cents": 1,
                    "discount_percent_off": 1,
                    "discount_amount_off": 1,
                    "discounts": [
                        {"discount_percent_off": 1, "discount_amount_off": 1}
                    ],
                    "next_payment_attempt_unix": 1,
                    "payment_intent_status": "canceled",
                    "payment_intent_statusses": ["canceled"],
                }
            ],
            "has_open_invoices": True,
            "cancels_immediately": True,
            "pending_change": {
                "next_tier": "free",
                "next_billing_period": "monthly_period",
                "timestamp_seconds": 1,
                "kind": "change",
            },
            "has_used_starter_coupon_on_account": True,
            "has_used_creator_coupon_on_account": True,
            "is_eligible_for_starter_promo": True,
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).user.subscription

    result = service.get()

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/user/subscription"
    assert result is not None
