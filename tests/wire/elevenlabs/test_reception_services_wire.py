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
EXPECTED_REQUEST_TESTS = 6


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
        [
            {
                "pricing_mode": "fixed",
                "intake_questions": [
                    {
                        "id": "test-value",
                        "label": "test-value",
                        "kind": "text",
                        "options": ["test-value"],
                        "required": True,
                        "is_active": True,
                    }
                ],
                "groups": [{"label": "test-value", "rank": 0}],
                "ungrouped_rank": 0,
                "name": "test-value",
                "description": "test-value",
                "variants": [
                    {
                        "id": "test-value",
                        "duration_minutes": 43200,
                        "price": 0,
                        "is_active": True,
                    }
                ],
                "kind": "classic",
                "buffer_minutes": 0,
                "service_location": "business",
                "add_ons": [
                    {
                        "id": "test-value",
                        "name": "test-value",
                        "description": "test-value",
                        "add_duration_minutes": 0,
                        "add_price": 0,
                    }
                ],
                "max_participants": 2,
                "capacity": 1,
                "is_active": True,
                "any_staff_member": True,
                "staff_ids": ["test-value"],
                "asset_ids": ["test-value"],
                "advance_booking_minutes": 0,
                "location_ids": ["test-value"],
                "display_on_booking_page": True,
                "travel_minutes": 0,
                "travel_before": True,
                "travel_after": True,
                "promotions": [
                    {
                        "id": "test-value",
                        "name": "test-value",
                        "target": "service",
                        "variant_id": "test-value",
                        "add_on_id": "test-value",
                        "promotional_price": 0,
                        "days_of_week": [0],
                        "start_date": "test-value",
                        "end_date": "test-value",
                        "is_active": True,
                    }
                ],
                "id": "test-value",
                "created_at_unix": 1,
                "updated_at_unix": 1,
                "duration_minutes": 1,
                "price": 1,
            }
        ],
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).reception.services

    result = service.list(
        staff_id="test-value",
        asset_id="test-value",
        is_active=True,
        kind="classic",
        xi_workspace_id="test-value",
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/reception/services"
    assert captured.query.get("staff_id") == ["test-value"]
    assert captured.query.get("asset_id") == ["test-value"]
    assert captured.query.get("is_active") == ["true"]
    assert captured.query.get("kind") == ["classic"]
    assert captured.headers.get("xi-workspace-id") == "test-value"
    assert result is not None


def test_create_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "pricing_mode": "fixed",
            "intake_questions": [
                {
                    "id": "test-value",
                    "label": "test-value",
                    "kind": "text",
                    "options": ["test-value"],
                    "required": True,
                    "is_active": True,
                }
            ],
            "groups": [{"label": "test-value", "rank": 0}],
            "ungrouped_rank": 0,
            "name": "test-value",
            "description": "test-value",
            "variants": [
                {
                    "id": "test-value",
                    "duration_minutes": 43200,
                    "price": 0,
                    "is_active": True,
                }
            ],
            "kind": "classic",
            "buffer_minutes": 0,
            "service_location": "business",
            "add_ons": [
                {
                    "id": "test-value",
                    "name": "test-value",
                    "description": "test-value",
                    "add_duration_minutes": 0,
                    "add_price": 0,
                }
            ],
            "max_participants": 2,
            "capacity": 1,
            "is_active": True,
            "any_staff_member": True,
            "staff_ids": ["test-value"],
            "asset_ids": ["test-value"],
            "advance_booking_minutes": 0,
            "location_ids": ["test-value"],
            "display_on_booking_page": True,
            "travel_minutes": 0,
            "travel_before": True,
            "travel_after": True,
            "promotions": [
                {
                    "id": "test-value",
                    "name": "test-value",
                    "target": "service",
                    "variant_id": "test-value",
                    "add_on_id": "test-value",
                    "promotional_price": 0,
                    "days_of_week": [0],
                    "start_date": "test-value",
                    "end_date": "test-value",
                    "is_active": True,
                }
            ],
            "id": "test-value",
            "created_at_unix": 1,
            "updated_at_unix": 1,
            "duration_minutes": 1,
            "price": 1,
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).reception.services

    result = service.create(
        xi_workspace_id="test-value",
        pricing_mode="fixed",
        intake_questions=[
            {
                "id": "test-value",
                "label": "test-value",
                "kind": "text",
                "options": ["test-value"],
                "required": True,
                "is_active": True,
            }
        ],
        groups=[{"label": "test-value", "rank": 0}],
        ungrouped_rank=0,
        name="test-value",
        description="test-value",
        variants=[
            {
                "id": "test-value",
                "duration_minutes": 43200,
                "price": 0,
                "is_active": True,
            }
        ],
        kind="classic",
        buffer_minutes=0,
        service_location="business",
        add_ons=[
            {
                "id": "test-value",
                "name": "test-value",
                "description": "test-value",
                "add_duration_minutes": 0,
                "add_price": 0,
            }
        ],
        max_participants=2,
        capacity=1,
        is_active=True,
        any_staff_member=True,
        staff_ids=["test-value"],
        asset_ids=["test-value"],
        advance_booking_minutes=0,
        location_ids=["test-value"],
        display_on_booking_page=True,
        travel_minutes=0,
        travel_before=True,
        travel_after=True,
        promotions=[
            {
                "id": "test-value",
                "name": "test-value",
                "target": "service",
                "variant_id": "test-value",
                "add_on_id": "test-value",
                "promotional_price": 0,
                "days_of_week": [0],
                "start_date": "test-value",
                "end_date": "test-value",
                "is_active": True,
            }
        ],
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/reception/services"
    assert captured.headers.get("xi-workspace-id") == "test-value"
    assert captured.json_body == {
        "pricing_mode": "fixed",
        "intake_questions": [
            {
                "id": "test-value",
                "label": "test-value",
                "kind": "text",
                "options": ["test-value"],
                "required": True,
                "is_active": True,
            }
        ],
        "groups": [{"label": "test-value", "rank": 0}],
        "ungrouped_rank": 0,
        "name": "test-value",
        "description": "test-value",
        "variants": [
            {
                "id": "test-value",
                "duration_minutes": 43200,
                "price": 0,
                "is_active": True,
            }
        ],
        "kind": "classic",
        "buffer_minutes": 0,
        "service_location": "business",
        "add_ons": [
            {
                "id": "test-value",
                "name": "test-value",
                "description": "test-value",
                "add_duration_minutes": 0,
                "add_price": 0,
            }
        ],
        "max_participants": 2,
        "capacity": 1,
        "is_active": True,
        "any_staff_member": True,
        "staff_ids": ["test-value"],
        "asset_ids": ["test-value"],
        "advance_booking_minutes": 0,
        "location_ids": ["test-value"],
        "display_on_booking_page": True,
        "travel_minutes": 0,
        "travel_before": True,
        "travel_after": True,
        "promotions": [
            {
                "id": "test-value",
                "name": "test-value",
                "target": "service",
                "variant_id": "test-value",
                "add_on_id": "test-value",
                "promotional_price": 0,
                "days_of_week": [0],
                "start_date": "test-value",
                "end_date": "test-value",
                "is_active": True,
            }
        ],
    }
    assert result is not None


def test_get_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "pricing_mode": "fixed",
            "intake_questions": [
                {
                    "id": "test-value",
                    "label": "test-value",
                    "kind": "text",
                    "options": ["test-value"],
                    "required": True,
                    "is_active": True,
                }
            ],
            "groups": [{"label": "test-value", "rank": 0}],
            "ungrouped_rank": 0,
            "name": "test-value",
            "description": "test-value",
            "variants": [
                {
                    "id": "test-value",
                    "duration_minutes": 43200,
                    "price": 0,
                    "is_active": True,
                }
            ],
            "kind": "classic",
            "buffer_minutes": 0,
            "service_location": "business",
            "add_ons": [
                {
                    "id": "test-value",
                    "name": "test-value",
                    "description": "test-value",
                    "add_duration_minutes": 0,
                    "add_price": 0,
                }
            ],
            "max_participants": 2,
            "capacity": 1,
            "is_active": True,
            "any_staff_member": True,
            "staff_ids": ["test-value"],
            "asset_ids": ["test-value"],
            "advance_booking_minutes": 0,
            "location_ids": ["test-value"],
            "display_on_booking_page": True,
            "travel_minutes": 0,
            "travel_before": True,
            "travel_after": True,
            "promotions": [
                {
                    "id": "test-value",
                    "name": "test-value",
                    "target": "service",
                    "variant_id": "test-value",
                    "add_on_id": "test-value",
                    "promotional_price": 0,
                    "days_of_week": [0],
                    "start_date": "test-value",
                    "end_date": "test-value",
                    "is_active": True,
                }
            ],
            "id": "test-value",
            "created_at_unix": 1,
            "updated_at_unix": 1,
            "duration_minutes": 1,
            "price": 1,
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).reception.services

    result = service.get(service_id="test-value", xi_workspace_id="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/reception/services/test-value"
    assert captured.headers.get("xi-workspace-id") == "test-value"
    assert result is not None


def test_update_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "service": {
                "pricing_mode": "fixed",
                "intake_questions": [
                    {
                        "id": "test-value",
                        "label": "test-value",
                        "options": ["test-value"],
                        "required": True,
                        "is_active": True,
                    }
                ],
                "groups": [{"label": "test-value", "rank": 0}],
                "ungrouped_rank": 0,
                "name": "test-value",
                "description": "test-value",
                "variants": [
                    {
                        "id": "test-value",
                        "duration_minutes": 43200,
                        "price": 0,
                        "is_active": True,
                    }
                ],
                "kind": "classic",
                "buffer_minutes": 0,
                "service_location": "business",
                "add_ons": [
                    {
                        "id": "test-value",
                        "name": "test-value",
                        "description": "test-value",
                        "add_duration_minutes": 0,
                        "add_price": 0,
                    }
                ],
                "max_participants": 2,
                "capacity": 1,
                "is_active": True,
                "any_staff_member": True,
                "staff_ids": ["test-value"],
                "asset_ids": ["test-value"],
                "advance_booking_minutes": 0,
                "location_ids": ["test-value"],
                "display_on_booking_page": True,
                "travel_minutes": 0,
                "travel_before": True,
                "travel_after": True,
                "promotions": [
                    {
                        "id": "test-value",
                        "name": "test-value",
                        "variant_id": "test-value",
                        "add_on_id": "test-value",
                        "promotional_price": 0,
                        "days_of_week": [0],
                        "start_date": "test-value",
                        "end_date": "test-value",
                        "is_active": True,
                    }
                ],
                "id": "test-value",
                "created_at_unix": 1,
                "updated_at_unix": 1,
                "duration_minutes": 1,
                "price": 1,
            },
            "has_affected_events": True,
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).reception.services

    result = service.update(
        service_id="test-value",
        xi_workspace_id="test-value",
        pricing_mode="fixed",
        intake_questions=[
            {
                "id": "test-value",
                "label": "test-value",
                "kind": "text",
                "options": ["test-value"],
                "required": True,
                "is_active": True,
            }
        ],
        groups=[{"label": "test-value", "rank": 0}],
        ungrouped_rank=1,
        name="test-value",
        description="test-value",
        variants=[
            {
                "id": "test-value",
                "duration_minutes": 43200,
                "price": 0,
                "is_active": True,
            }
        ],
        kind="classic",
        buffer_minutes=1,
        service_location="business",
        add_ons=[
            {
                "id": "test-value",
                "name": "test-value",
                "description": "test-value",
                "add_duration_minutes": 0,
                "add_price": 0,
            }
        ],
        max_participants=2,
        capacity=1,
        is_active=True,
        any_staff_member=True,
        staff_ids=["test-value"],
        asset_ids=["test-value"],
        advance_booking_minutes=1,
        location_ids=["test-value"],
        display_on_booking_page=True,
        travel_minutes=1,
        travel_before=True,
        travel_after=True,
        promotions=[
            {
                "id": "test-value",
                "name": "test-value",
                "target": "service",
                "variant_id": "test-value",
                "add_on_id": "test-value",
                "promotional_price": 0,
                "days_of_week": [0],
                "start_date": "test-value",
                "end_date": "test-value",
                "is_active": True,
            }
        ],
        duration_minutes=43200,
        price=0,
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "PUT"
    assert captured.path == "/v1/reception/services/test-value"
    assert captured.headers.get("xi-workspace-id") == "test-value"
    assert captured.json_body == {
        "pricing_mode": "fixed",
        "intake_questions": [
            {
                "id": "test-value",
                "label": "test-value",
                "kind": "text",
                "options": ["test-value"],
                "required": True,
                "is_active": True,
            }
        ],
        "groups": [{"label": "test-value", "rank": 0}],
        "ungrouped_rank": 1,
        "name": "test-value",
        "description": "test-value",
        "variants": [
            {
                "id": "test-value",
                "duration_minutes": 43200,
                "price": 0,
                "is_active": True,
            }
        ],
        "kind": "classic",
        "buffer_minutes": 1,
        "service_location": "business",
        "add_ons": [
            {
                "id": "test-value",
                "name": "test-value",
                "description": "test-value",
                "add_duration_minutes": 0,
                "add_price": 0,
            }
        ],
        "max_participants": 2,
        "capacity": 1,
        "is_active": True,
        "any_staff_member": True,
        "staff_ids": ["test-value"],
        "asset_ids": ["test-value"],
        "advance_booking_minutes": 1,
        "location_ids": ["test-value"],
        "display_on_booking_page": True,
        "travel_minutes": 1,
        "travel_before": True,
        "travel_after": True,
        "promotions": [
            {
                "id": "test-value",
                "name": "test-value",
                "target": "service",
                "variant_id": "test-value",
                "add_on_id": "test-value",
                "promotional_price": 0,
                "days_of_week": [0],
                "start_date": "test-value",
                "end_date": "test-value",
                "is_active": True,
            }
        ],
        "duration_minutes": 43200,
        "price": 0,
    }
    assert result is not None


def test_delete_sends_real_wire_request(transport):
    stub = transport(200, {"key": "test-value"}, "application/json")
    service = BaseElevenLabs(base_url=BASE_URL).reception.services

    result = service.delete(service_id="test-value", xi_workspace_id="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "DELETE"
    assert captured.path == "/v1/reception/services/test-value"
    assert captured.headers.get("xi-workspace-id") == "test-value"
    assert result is not None


def test_confirm_update_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "service": {
                "pricing_mode": "fixed",
                "intake_questions": [
                    {
                        "id": "test-value",
                        "label": "test-value",
                        "options": ["test-value"],
                        "required": True,
                        "is_active": True,
                    }
                ],
                "groups": [{"label": "test-value", "rank": 0}],
                "ungrouped_rank": 0,
                "name": "test-value",
                "description": "test-value",
                "variants": [
                    {
                        "id": "test-value",
                        "duration_minutes": 43200,
                        "price": 0,
                        "is_active": True,
                    }
                ],
                "kind": "classic",
                "buffer_minutes": 0,
                "service_location": "business",
                "add_ons": [
                    {
                        "id": "test-value",
                        "name": "test-value",
                        "description": "test-value",
                        "add_duration_minutes": 0,
                        "add_price": 0,
                    }
                ],
                "max_participants": 2,
                "capacity": 1,
                "is_active": True,
                "any_staff_member": True,
                "staff_ids": ["test-value"],
                "asset_ids": ["test-value"],
                "advance_booking_minutes": 0,
                "location_ids": ["test-value"],
                "display_on_booking_page": True,
                "travel_minutes": 0,
                "travel_before": True,
                "travel_after": True,
                "promotions": [
                    {
                        "id": "test-value",
                        "name": "test-value",
                        "variant_id": "test-value",
                        "add_on_id": "test-value",
                        "promotional_price": 0,
                        "days_of_week": [0],
                        "start_date": "test-value",
                        "end_date": "test-value",
                        "is_active": True,
                    }
                ],
                "id": "test-value",
                "created_at_unix": 1,
                "updated_at_unix": 1,
                "duration_minutes": 1,
                "price": 1,
            },
            "has_affected_events": True,
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).reception.services

    result = service.confirm_update(
        service_id="test-value",
        reprice=True,
        xi_workspace_id="test-value",
        pricing_mode="fixed",
        intake_questions=[
            {
                "id": "test-value",
                "label": "test-value",
                "kind": "text",
                "options": ["test-value"],
                "required": True,
                "is_active": True,
            }
        ],
        groups=[{"label": "test-value", "rank": 0}],
        ungrouped_rank=1,
        name="test-value",
        description="test-value",
        variants=[
            {
                "id": "test-value",
                "duration_minutes": 43200,
                "price": 0,
                "is_active": True,
            }
        ],
        kind="classic",
        buffer_minutes=1,
        service_location="business",
        add_ons=[
            {
                "id": "test-value",
                "name": "test-value",
                "description": "test-value",
                "add_duration_minutes": 0,
                "add_price": 0,
            }
        ],
        max_participants=2,
        capacity=1,
        is_active=True,
        any_staff_member=True,
        staff_ids=["test-value"],
        asset_ids=["test-value"],
        advance_booking_minutes=1,
        location_ids=["test-value"],
        display_on_booking_page=True,
        travel_minutes=1,
        travel_before=True,
        travel_after=True,
        promotions=[
            {
                "id": "test-value",
                "name": "test-value",
                "target": "service",
                "variant_id": "test-value",
                "add_on_id": "test-value",
                "promotional_price": 0,
                "days_of_week": [0],
                "start_date": "test-value",
                "end_date": "test-value",
                "is_active": True,
            }
        ],
        duration_minutes=43200,
        price=0,
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/reception/services/test-value/confirm-update"
    assert captured.query.get("reprice") == ["true"]
    assert captured.headers.get("xi-workspace-id") == "test-value"
    assert captured.json_body == {
        "pricing_mode": "fixed",
        "intake_questions": [
            {
                "id": "test-value",
                "label": "test-value",
                "kind": "text",
                "options": ["test-value"],
                "required": True,
                "is_active": True,
            }
        ],
        "groups": [{"label": "test-value", "rank": 0}],
        "ungrouped_rank": 1,
        "name": "test-value",
        "description": "test-value",
        "variants": [
            {
                "id": "test-value",
                "duration_minutes": 43200,
                "price": 0,
                "is_active": True,
            }
        ],
        "kind": "classic",
        "buffer_minutes": 1,
        "service_location": "business",
        "add_ons": [
            {
                "id": "test-value",
                "name": "test-value",
                "description": "test-value",
                "add_duration_minutes": 0,
                "add_price": 0,
            }
        ],
        "max_participants": 2,
        "capacity": 1,
        "is_active": True,
        "any_staff_member": True,
        "staff_ids": ["test-value"],
        "asset_ids": ["test-value"],
        "advance_booking_minutes": 1,
        "location_ids": ["test-value"],
        "display_on_booking_page": True,
        "travel_minutes": 1,
        "travel_before": True,
        "travel_after": True,
        "promotions": [
            {
                "id": "test-value",
                "name": "test-value",
                "target": "service",
                "variant_id": "test-value",
                "add_on_id": "test-value",
                "promotional_price": 0,
                "days_of_week": [0],
                "start_date": "test-value",
                "end_date": "test-value",
                "is_active": True,
            }
        ],
        "duration_minutes": 43200,
        "price": 0,
    }
    assert result is not None
