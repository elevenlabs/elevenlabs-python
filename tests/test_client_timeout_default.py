import httpx

from elevenlabs.client import AsyncElevenLabs, ElevenLabs


def _recording_transport(seen: list) -> httpx.MockTransport:
    def handler(request: httpx.Request) -> httpx.Response:
        seen.append(request)
        return httpx.Response(200, json=[])

    return httpx.MockTransport(handler)


def test_custom_http_client_timeout_is_not_replaced_with_240() -> None:
    seen: list = []
    with httpx.Client(transport=_recording_transport(seen), timeout=7) as http:
        client = ElevenLabs(api_key="test", httpx_client=http)
        client.models.list()
    assert seen[0].extensions["timeout"] == {
        "connect": 7,
        "read": 7,
        "write": 7,
        "pool": 7,
    }


def test_explicit_timeout_still_wins_over_the_http_client() -> None:
    seen: list = []
    with httpx.Client(transport=_recording_transport(seen), timeout=7) as http:
        client = ElevenLabs(api_key="test", httpx_client=http, timeout=3)
        client.models.list()
    assert seen[0].extensions["timeout"]["read"] == 3


def test_own_http_client_keeps_the_240_second_default() -> None:
    assert ElevenLabs(api_key="test")._client_wrapper.get_timeout() == 240


def test_async_custom_http_client_timeout_is_kept() -> None:
    http = httpx.AsyncClient(transport=_recording_transport([]), timeout=7)
    client = AsyncElevenLabs(api_key="test", httpx_client=http)
    assert client._client_wrapper.get_timeout() == 7
