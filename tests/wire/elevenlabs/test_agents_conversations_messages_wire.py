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


def test_text_search_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "meta": {"total": 1, "page": 1, "page_size": 1},
            "results": [
                {
                    "conversation_id": "test-value",
                    "agent_id": "test-value",
                    "agent_name": "test-value",
                    "transcript_index": 1,
                    "chunk_text": "test-value",
                    "chunk_highlights": [{"value": "test-value", "is_hit": True}],
                    "score": 1,
                    "conversation_start_time_unix_secs": 1,
                }
            ],
            "next_cursor": "test-value",
            "has_more": True,
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.conversations.messages

    result = service.text_search(
        text_query="test-value",
        agent_id="test-value",
        visited_agent_ids=["test-value"],
        visited_agent_branch_ids=["test-value"],
        triggered_procedure_ids=["test-value"],
        call_successful="success",
        call_start_before_unix=1,
        call_start_after_unix=1,
        call_duration_min_secs=1,
        call_duration_max_secs=1,
        rating_max=1,
        rating_min=1,
        has_feedback_comment=True,
        user_id="test-value",
        evaluation_params=["test-value"],
        data_collection_params=["test-value"],
        dynamic_variable_params=["test-value"],
        tool_names=["test-value"],
        tool_names_successful=["test-value"],
        tool_names_errored=["test-value"],
        tool_ids=["test-value"],
        tool_ids_successful=["test-value"],
        tool_ids_errored=["test-value"],
        include_invalid_tool_calls=True,
        main_languages=["test-value"],
        phone_number_ids=["test-value"],
        whatsapp_phone_number_ids=["test-value"],
        exclude_statuses=["initiated"],
        termination_reasons=["test-value"],
        page_size=1,
        summary_mode="exclude",
        conversation_initiation_source="unknown",
        text_only=True,
        conversation_product_type="agents",
        branch_id="test-value",
        version_id="test-value",
        topic_ids=["test-value"],
        sort_by="search_score",
        cursor="test-value",
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/convai/conversations/messages/text-search"
    assert captured.query.get("text_query") == ["test-value"]
    assert captured.query.get("agent_id") == ["test-value"]
    assert captured.query.get("visited_agent_ids") == ["test-value"]
    assert captured.query.get("visited_agent_branch_ids") == ["test-value"]
    assert captured.query.get("triggered_procedure_ids") == ["test-value"]
    assert captured.query.get("call_successful") == ["success"]
    assert captured.query.get("call_start_before_unix") == ["1"]
    assert captured.query.get("call_start_after_unix") == ["1"]
    assert captured.query.get("call_duration_min_secs") == ["1"]
    assert captured.query.get("call_duration_max_secs") == ["1"]
    assert captured.query.get("rating_max") == ["1"]
    assert captured.query.get("rating_min") == ["1"]
    assert captured.query.get("has_feedback_comment") == ["true"]
    assert captured.query.get("user_id") == ["test-value"]
    assert captured.query.get("evaluation_params") == ["test-value"]
    assert captured.query.get("data_collection_params") == ["test-value"]
    assert captured.query.get("dynamic_variable_params") == ["test-value"]
    assert captured.query.get("tool_names") == ["test-value"]
    assert captured.query.get("tool_names_successful") == ["test-value"]
    assert captured.query.get("tool_names_errored") == ["test-value"]
    assert captured.query.get("tool_ids") == ["test-value"]
    assert captured.query.get("tool_ids_successful") == ["test-value"]
    assert captured.query.get("tool_ids_errored") == ["test-value"]
    assert captured.query.get("include_invalid_tool_calls") == ["true"]
    assert captured.query.get("main_languages") == ["test-value"]
    assert captured.query.get("phone_number_ids") == ["test-value"]
    assert captured.query.get("whatsapp_phone_number_ids") == ["test-value"]
    assert captured.query.get("exclude_statuses") == ["initiated"]
    assert captured.query.get("termination_reasons") == ["test-value"]
    assert captured.query.get("page_size") == ["1"]
    assert captured.query.get("summary_mode") == ["exclude"]
    assert captured.query.get("conversation_initiation_source") == ["unknown"]
    assert captured.query.get("text_only") == ["true"]
    assert captured.query.get("conversation_product_type") == ["agents"]
    assert captured.query.get("branch_id") == ["test-value"]
    assert captured.query.get("version_id") == ["test-value"]
    assert captured.query.get("topic_ids") == ["test-value"]
    assert captured.query.get("sort_by") == ["search_score"]
    assert captured.query.get("cursor") == ["test-value"]
    assert result is not None


def test_search_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "meta": {"total": 1, "page": 1, "page_size": 1},
            "results": [
                {
                    "conversation_id": "test-value",
                    "agent_id": "test-value",
                    "agent_name": "test-value",
                    "transcript_index": 1,
                    "chunk_text": "test-value",
                    "chunk_highlights": [{"value": "test-value", "is_hit": True}],
                    "score": 1,
                    "conversation_start_time_unix_secs": 1,
                }
            ],
            "next_cursor": "test-value",
            "has_more": True,
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.conversations.messages

    result = service.search(
        text_query="test-value",
        agent_id="test-value",
        branch_id="test-value",
        page_size=1,
        cursor="test-value",
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/convai/conversations/messages/smart-search"
    assert captured.query.get("text_query") == ["test-value"]
    assert captured.query.get("agent_id") == ["test-value"]
    assert captured.query.get("branch_id") == ["test-value"]
    assert captured.query.get("page_size") == ["1"]
    assert captured.query.get("cursor") == ["test-value"]
    assert result is not None
