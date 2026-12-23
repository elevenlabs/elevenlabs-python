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
EXPECTED_REQUEST_TESTS = 4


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
            "crawl_jobs": [
                {
                    "type": "discovery",
                    "seed_url": "test-value",
                    "pattern": "test-value",
                    "exclude_patterns": ["test-value"],
                    "max_pages": 1,
                    "auto_discover": True,
                    "status": "queued",
                    "pages_identified": 1,
                    "pages_scraped": 1,
                    "pages_skipped": 1,
                    "pages_failed": 1,
                    "root_folder_id": "test-value",
                    "updated_at": 1,
                    "id": "test-value",
                    "created_at": 1,
                }
            ],
            "next_cursor": "test-value",
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.knowledge_base.crawl_jobs

    result = service.list(
        include_job_ids=["test-value"], page_size=1, cursor="test-value"
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/convai/knowledge-base/crawl"
    assert captured.query.get("include_job_ids") == ["test-value"]
    assert captured.query.get("page_size") == ["1"]
    assert captured.query.get("cursor") == ["test-value"]
    assert result is not None


def test_create_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "id": "test-value",
            "type": "discovery",
            "root_folder_id": "test-value",
            "status": "test-value",
            "created_at": 1,
            "folder_path": [{"id": "test-value"}],
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.knowledge_base.crawl_jobs

    result = service.create(
        url="test-value",
        max_depth=1,
        max_pages=1,
        pattern="test-value",
        exclude_patterns=["test-value"],
        sitemap_urls=["test-value"],
        parent_folder_id="test-value",
        enable_auto_sync=True,
        auto_remove=True,
        auto_discover=True,
        minimum_frequency_days=1,
    )

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/convai/knowledge-base/crawl"
    assert captured.json_body == {
        "url": "test-value",
        "max_depth": 1,
        "max_pages": 1,
        "pattern": "test-value",
        "exclude_patterns": ["test-value"],
        "sitemap_urls": ["test-value"],
        "parent_folder_id": "test-value",
        "enable_auto_sync": True,
        "auto_remove": True,
        "auto_discover": True,
        "minimum_frequency_days": 1,
    }
    assert result is not None


def test_get_sends_real_wire_request(transport):
    stub = transport(
        200,
        {
            "type": "discovery",
            "seed_url": "test-value",
            "pattern": "test-value",
            "exclude_patterns": ["test-value"],
            "max_pages": 1,
            "auto_discover": True,
            "status": "queued",
            "pages_identified": 1,
            "pages_scraped": 1,
            "pages_skipped": 1,
            "pages_failed": 1,
            "root_folder_id": "test-value",
            "updated_at": 1,
            "id": "test-value",
            "created_at": 1,
        },
        "application/json",
    )
    service = BaseElevenLabs(base_url=BASE_URL).agents.knowledge_base.crawl_jobs

    result = service.get(crawl_job_id="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "GET"
    assert captured.path == "/v1/convai/knowledge-base/crawl/test-value"
    assert result is not None


def test_cancel_sends_real_wire_request(transport):
    stub = transport(200, {}, "application/json")
    service = BaseElevenLabs(base_url=BASE_URL).agents.knowledge_base.crawl_jobs

    result = service.cancel(crawl_job_id="test-value")

    assert len(stub.captured) == 1
    captured = stub.captured[0]
    assert captured.method == "POST"
    assert captured.path == "/v1/convai/knowledge-base/crawl/test-value/cancel"
    assert result is not None
