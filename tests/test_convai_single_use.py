import asyncio
import base64
import json
import queue
import sys
import threading
import time
from unittest.mock import MagicMock

import pytest
from websockets.sync.server import serve

from elevenlabs.conversational_ai.conversation import AsyncConversation, Conversation
from elevenlabs.conversational_ai.default_audio_interface import AsyncDefaultAudioInterface, DefaultAudioInterface


@pytest.fixture
def pyaudio(monkeypatch):
    module = MagicMock()
    monkeypatch.setitem(sys.modules, "pyaudio", module)
    return module


@pytest.fixture
def server():
    connections: "queue.Queue[queue.Queue[dict]]" = queue.Queue()

    def handler(ws):
        received: "queue.Queue[dict]" = queue.Queue()
        connections.put(received)
        for message in ws:
            received.put(json.loads(message))

    srv = serve(handler, "127.0.0.1", 0)
    thread = threading.Thread(target=srv.serve_forever, daemon=True)
    thread.start()
    yield "http://127.0.0.1:{}".format(srv.socket.getsockname()[1]), connections
    srv.shutdown()
    thread.join(timeout=5)


def make_client(url):
    client = MagicMock()
    client._client_wrapper.get_base_url.return_value = url
    client.conversational_ai.conversations.get_signed_url.return_value.signed_url = url.replace("http", "ws", 1)
    return client


def make_conversation(cls, url, audio=None, requires_auth=False):
    return cls(make_client(url), "agent", requires_auth=requires_auth, client_tools=MagicMock(), audio_interface=audio)


def microphones(pyaudio):
    return [
        call.kwargs["stream_callback"]
        for call in pyaudio.PyAudio.return_value.open.call_args_list
        if call.kwargs.get("input")
    ]


def wait_for_microphones(pyaudio, count):
    deadline = time.monotonic() + 5
    while len(microphones(pyaudio)) < count:
        assert time.monotonic() < deadline
        time.sleep(0.01)
    return microphones(pyaudio)


def next_audio_chunk(received):
    while True:
        message = received.get(timeout=5)
        if "user_audio_chunk" in message:
            return base64.b64decode(message["user_audio_chunk"])


def audio_chunks_so_far(received):
    chunks = []
    while not received.empty():
        message = received.get_nowait()
        if "user_audio_chunk" in message:
            chunks.append(base64.b64decode(message["user_audio_chunk"]))
    return chunks


def in_thread(fn):
    return asyncio.get_running_loop().run_in_executor(None, fn)


def test_restarted_audio_interface_feeds_only_the_latest_conversation(server, pyaudio):
    url, connections = server
    audio = DefaultAudioInterface()
    first = make_conversation(Conversation, url, audio)
    second = make_conversation(Conversation, url, audio)
    try:
        first.start_session()
        first_received = connections.get(timeout=5)
        [old_microphone] = wait_for_microphones(pyaudio, 1)
        second.start_session()
        second_received = connections.get(timeout=5)
        _, new_microphone = wait_for_microphones(pyaudio, 2)

        old_microphone(b"old", 0, None, 0)
        new_microphone(b"new", 0, None, 0)

        assert next_audio_chunk(second_received) == b"new"
        assert audio_chunks_so_far(second_received) == []
        assert audio_chunks_so_far(first_received) == []
    finally:
        second.end_session()
        first.end_session()


@pytest.mark.asyncio
async def test_async_microphone_audio_from_another_thread_reaches_the_agent(server, pyaudio):
    url, connections = server
    conversation = make_conversation(AsyncConversation, url, AsyncDefaultAudioInterface())
    try:
        await conversation.start_session()
        received = await in_thread(lambda: connections.get(timeout=5))
        [microphone] = await in_thread(lambda: wait_for_microphones(pyaudio, 1))

        frame = threading.Thread(target=microphone, args=(b"hello", 0, None, 0))
        frame.start()
        frame.join()

        assert await in_thread(lambda: next_audio_chunk(received)) == b"hello"
    finally:
        await conversation.end_session()
        await asyncio.wait_for(conversation.wait_for_session_end(), timeout=5)


@pytest.mark.asyncio
async def test_restarted_async_audio_interface_feeds_only_the_latest_conversation(server, pyaudio):
    url, connections = server
    audio = AsyncDefaultAudioInterface()
    first = make_conversation(AsyncConversation, url, audio)
    second = make_conversation(AsyncConversation, url, audio)
    try:
        await first.start_session()
        first_received = await in_thread(lambda: connections.get(timeout=5))
        [old_microphone] = await in_thread(lambda: wait_for_microphones(pyaudio, 1))
        await second.start_session()
        second_received = await in_thread(lambda: connections.get(timeout=5))
        _, new_microphone = await in_thread(lambda: wait_for_microphones(pyaudio, 2))

        await in_thread(lambda: old_microphone(b"old", 0, None, 0))
        await in_thread(lambda: new_microphone(b"new", 0, None, 0))

        assert await in_thread(lambda: next_audio_chunk(second_received)) == b"new"
        assert audio_chunks_so_far(second_received) == []
        assert audio_chunks_so_far(first_received) == []
    finally:
        await second.end_session()
        await first.end_session()
        await asyncio.wait_for(asyncio.gather(first.wait_for_session_end(), second.wait_for_session_end()), timeout=5)


def test_starting_a_live_conversation_raises_without_reconnecting(server):
    url, connections = server
    conversation = make_conversation(Conversation, url)
    try:
        conversation.start_session()
        connections.get(timeout=5)
        with pytest.raises(RuntimeError, match="create a new conversation"):
            conversation.start_session()
    finally:
        conversation.end_session()
        conversation.wait_for_session_end()
    assert connections.empty()


@pytest.mark.parametrize("started", [True, False])
def test_starting_an_ended_conversation_raises(server, started):
    url, connections = server
    conversation = make_conversation(Conversation, url)
    if started:
        conversation.start_session()
        connections.get(timeout=5)
    conversation.end_session()
    with pytest.raises(RuntimeError, match="create a new conversation"):
        conversation.start_session()


def test_failed_signed_url_fetch_can_be_retried(server):
    url, connections = server
    conversation = make_conversation(Conversation, url, requires_auth=True)
    get_signed_url = conversation.client.conversational_ai.conversations.get_signed_url
    get_signed_url.side_effect = [OSError("network down"), get_signed_url.return_value]
    with pytest.raises(OSError, match="network down"):
        conversation.start_session()
    try:
        conversation.start_session()
        connections.get(timeout=5)
    finally:
        conversation.end_session()
        conversation.wait_for_session_end()


@pytest.mark.asyncio
async def test_starting_a_live_async_conversation_raises_without_reconnecting(server):
    url, connections = server
    conversation = make_conversation(AsyncConversation, url)
    try:
        await conversation.start_session()
        await in_thread(lambda: connections.get(timeout=5))
        with pytest.raises(RuntimeError, match="create a new conversation"):
            await conversation.start_session()
    finally:
        await conversation.end_session()
        await asyncio.wait_for(conversation.wait_for_session_end(), timeout=5)
    assert connections.empty()


@pytest.mark.parametrize("started", [True, False])
@pytest.mark.asyncio
async def test_starting_an_ended_async_conversation_raises(server, started):
    url, connections = server
    conversation = make_conversation(AsyncConversation, url)
    if started:
        await conversation.start_session()
        await in_thread(lambda: connections.get(timeout=5))
    await conversation.end_session()
    with pytest.raises(RuntimeError, match="create a new conversation"):
        await conversation.start_session()
    if started:
        await asyncio.wait_for(conversation.wait_for_session_end(), timeout=5)


@pytest.mark.asyncio
async def test_concurrent_async_starts_open_one_session(server):
    url, connections = server
    conversation = make_conversation(AsyncConversation, url, requires_auth=True)
    try:
        results = await asyncio.gather(
            conversation.start_session(), conversation.start_session(), return_exceptions=True
        )
        await in_thread(lambda: connections.get(timeout=5))
        assert sorted(type(result).__name__ for result in results) == ["NoneType", "RuntimeError"]
    finally:
        await conversation.end_session()
        await asyncio.wait_for(conversation.wait_for_session_end(), timeout=5)
    assert connections.empty()


@pytest.mark.asyncio
async def test_failed_async_signed_url_fetch_can_be_retried(server):
    url, connections = server
    conversation = make_conversation(AsyncConversation, url, requires_auth=True)
    get_signed_url = conversation.client.conversational_ai.conversations.get_signed_url
    get_signed_url.side_effect = [OSError("network down"), get_signed_url.return_value]
    with pytest.raises(OSError, match="network down"):
        await conversation.start_session()
    try:
        await conversation.start_session()
        await in_thread(lambda: connections.get(timeout=5))
    finally:
        await conversation.end_session()
        await asyncio.wait_for(conversation.wait_for_session_end(), timeout=5)


def test_ending_during_signed_url_fetch_opens_no_session(server):
    url, connections = server
    conversation = make_conversation(Conversation, url, requires_auth=True)
    get_signed_url = conversation.client.conversational_ai.conversations.get_signed_url
    signed_url = get_signed_url.return_value

    def end_then_return(**kwargs):
        conversation.end_session()
        return signed_url

    get_signed_url.side_effect = end_then_return
    conversation.start_session()
    assert conversation.wait_for_session_end() is None
    with pytest.raises(queue.Empty):
        connections.get(timeout=0.5)


@pytest.mark.asyncio
async def test_ending_async_during_signed_url_fetch_opens_no_session(server):
    url, connections = server
    conversation = make_conversation(AsyncConversation, url, requires_auth=True)
    get_signed_url = conversation.client.conversational_ai.conversations.get_signed_url
    signed_url = get_signed_url.return_value
    fetching = threading.Event()
    release = threading.Event()

    def block_then_return(**kwargs):
        fetching.set()
        release.wait(timeout=5)
        return signed_url

    get_signed_url.side_effect = block_then_return
    starting = asyncio.ensure_future(conversation.start_session())
    assert await in_thread(lambda: fetching.wait(timeout=5))
    await conversation.end_session()
    release.set()
    await starting
    assert await conversation.wait_for_session_end() is None
    with pytest.raises(queue.Empty):
        await in_thread(lambda: connections.get(timeout=0.5))
