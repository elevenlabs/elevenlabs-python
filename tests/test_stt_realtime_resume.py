"""Session resume for realtime speech-to-text, against scripted websocket legs."""

import asyncio
import base64
import json
from unittest.mock import AsyncMock, patch
from urllib.parse import parse_qsl, urlparse

import pytest
from websockets.exceptions import ConnectionClosedError, ConnectionClosedOK

from elevenlabs.realtime import resume as resume_module
from elevenlabs.realtime.connection import RealtimeEvents
from elevenlabs.realtime.scribe import AudioFormat, CommitStrategy, ScribeRealtime

RATE = 16000
SESSION_ID = "sess_1"


class _Drop:
    def __init__(self, code):
        self.code = code


class _End:
    pass


class FakeLeg:
    """One websocket leg: the test plays the server, the SDK the client."""

    def __init__(self):
        self.sent = []
        self.close_code = None
        self.close_reason = None
        self.closed = False
        self._inbox = asyncio.Queue()

    def push(self, message):
        self._inbox.put_nowait(json.dumps(message))

    def drop(self, code=1006, reason=None):
        self._inbox.put_nowait(_Drop(code))
        self.close_reason = reason

    async def recv(self):
        item = await self._inbox.get()
        if isinstance(item, _Drop):
            self.closed = True
            self.close_code = item.code
            raise ConnectionClosedError(None, None)
        if isinstance(item, _End):
            raise ConnectionClosedOK(None, None)
        return item

    def __aiter__(self):
        return self

    async def __anext__(self):
        try:
            return await self.recv()
        except ConnectionClosedOK:
            raise StopAsyncIteration

    async def send(self, raw):
        if self.closed:
            raise ConnectionClosedError(None, None)
        self.sent.append(json.loads(raw))

    async def close(self, code=1000, reason=""):
        if not self.closed:
            self.closed = True
            self.close_code = code
            self.close_reason = reason
            self._inbox.put_nowait(_End())

    def audio(self):
        return b"".join(
            base64.b64decode(m["audio_base_64"]) for m in self.sent if not m["commit"]
        )

    def kinds(self):
        return ["commit" if m["commit"] else "audio" for m in self.sent]


def started(token="tok_1", session_id=SESSION_ID):
    message = {"message_type": "session_started", "session_id": session_id, "config": {}}
    if token:
        message["resume_token"] = token
    return message


def committed(index, text=None):
    return {"message_type": "committed_transcript", "segment_index": index, "text": text or f"text {index}"}


def resumed(position_bytes, last=None, token="tok_2"):
    return {
        "message_type": "session_resumed",
        "session_id": SESSION_ID,
        "resume_token": token,
        "audio_position_seconds": position_bytes / 2 / RATE,
        "last_committed_transcript": last,
        "config": {},
    }


def pcm(n_samples, fill):
    return bytes([fill, 0]) * n_samples


def b64(data):
    return base64.b64encode(data).decode()


async def until(predicate, timeout=2.0):
    deadline = asyncio.get_running_loop().time() + timeout
    while not predicate():
        if asyncio.get_running_loop().time() > deadline:
            raise AssertionError("condition not met")
        await asyncio.sleep(0.005)


class Recorder:
    EVENTS = (
        RealtimeEvents.SESSION_STARTED,
        RealtimeEvents.COMMITTED_TRANSCRIPT,
        RealtimeEvents.RECONNECTING,
        RealtimeEvents.SESSION_RESUMED,
        RealtimeEvents.SESSION_STATE_RESET,
        RealtimeEvents.ERROR,
        RealtimeEvents.CLOSE,
    )

    def __init__(self, connection):
        self.events = []
        for event in self.EVENTS:
            connection.on(event, lambda data=None, event=event: self.events.append((event.value, data)))

    def names(self):
        return [name for name, _ in self.events]

    def commits(self):
        return [(d["segment_index"], d["text"]) for name, d in self.events if name == "committed_transcript"]


@pytest.fixture(autouse=True)
def fast_resume(monkeypatch):
    monkeypatch.setattr(resume_module, "reconnect_delay", lambda attempt: 0.0)
    monkeypatch.setattr(resume_module, "REPLAY_PACING_SECONDS", 0.0)


async def open_connection(legs, session_resume=True, commit_strategy=CommitStrategy.MANUAL):
    connect = AsyncMock(side_effect=legs)
    patcher = patch("elevenlabs.realtime.scribe.websocket_connect", connect)
    patcher.start()
    options = {
        "model_id": "scribe_v2_realtime",
        "audio_format": AudioFormat.PCM_16000,
        "sample_rate": RATE,
        "commit_strategy": commit_strategy,
    }
    if session_resume is not None:
        options["session_resume"] = session_resume
    connection = await ScribeRealtime(api_key="test-key").connect(options)
    return connection, connect, patcher


def headers_of(call):
    return call.kwargs["additional_headers"]


@pytest.mark.asyncio
async def test_resumes_and_resends_audio_from_the_resume_position():
    leg1, leg2 = FakeLeg(), FakeLeg()
    connection, connect, patcher = await open_connection([leg1, leg2], commit_strategy=CommitStrategy.VAD)
    try:
        events = Recorder(connection)
        leg1.push(started())
        a, b, c, d = pcm(3200, 1), pcm(3200, 2), pcm(3200, 3), pcm(1600, 4)
        for chunk in (a, b, c):
            await connection.send({"audio_base_64": b64(chunk)})
        leg1.push(committed(0))
        await until(lambda: events.commits() == [(0, "text 0")])

        leg1.drop()
        await until(lambda: connect.await_count == 2)
        await connection.send({"audio_base_64": b64(d)})
        assert leg2.sent == []

        position = len(a) + 1000
        leg2.push(resumed(position, last={"segment_index": 0, "text": "text 0"}))
        await until(lambda: connection._resume.live)

        assert leg2.audio() == (a + b + c + d)[position:]
        headers = headers_of(connect.call_args_list[1])
        assert headers == {
            "xi-api-key": "test-key",
            "xi-session-id": SESSION_ID,
            "xi-resume-token": "tok_1",
            "xi-resume-last-segment-index": "0",
        }
        assert connect.call_args_list[1].args[0] == connect.call_args_list[0].args[0]
        assert ("enable_session_resume", "true") in parse_qsl(urlparse(connect.call_args_list[0].args[0]).query)
        assert events.names() == ["session_started", "committed_transcript", "reconnecting", "session_resumed"]
        assert events.events[2][1]["session_id"] == SESSION_ID
        assert events.events[2][1]["attempt"] == 1
        assert events.events[2][1]["code"] == 1006

        await connection.send({"audio_base_64": b64(a)})
        assert leg2.audio().endswith(a)
        leg2.push(committed(1))
        await until(lambda: len(events.commits()) == 2)

        leg2.drop()
        leg3 = FakeLeg()
        connect.side_effect = [leg3]
        await until(lambda: connect.await_count == 3)
        headers = headers_of(connect.call_args_list[2])
        assert headers["xi-resume-token"] == "tok_2"
        assert headers["xi-resume-last-segment-index"] == "1"
    finally:
        await connection.close()
        patcher.stop()


@pytest.mark.asyncio
@pytest.mark.parametrize("position, expected_text", [(0, "Earlier speech"), (3200, None)])
async def test_replays_previous_text_only_at_the_start_of_the_session(position, expected_text, monkeypatch):
    leg1, leg2 = FakeLeg(), FakeLeg()
    connection, connect, patcher = await open_connection([leg1, leg2])
    try:
        leg1.push(started())
        first, second = pcm(3200, 1), pcm(3200, 2)
        monkeypatch.setattr(resume_module, "REPLAY_PIECE_BYTES", len(first))
        await connection.send({"audio_base_64": b64(first), "previous_text": "Earlier speech"})
        await connection.send({"audio_base_64": b64(second)})
        leg1.drop()
        await until(lambda: connect.await_count == 2)
        leg2.push(resumed(position))
        await until(lambda: connection._resume.live)

        assert leg2.audio() == (first + second)[position:]
        assert [message.get("previous_text") for message in leg2.sent] == [expected_text, None]
    finally:
        await connection.close()
        patcher.stop()


@pytest.mark.asyncio
async def test_replays_previous_text_sent_with_an_empty_first_chunk(monkeypatch):
    leg1, leg2 = FakeLeg(), FakeLeg()
    connection, connect, patcher = await open_connection([leg1, leg2])
    try:
        leg1.push(started())
        first, second = pcm(3200, 1), pcm(3200, 2)
        monkeypatch.setattr(resume_module, "REPLAY_PIECE_BYTES", len(first))
        await connection.send({"audio_base_64": "", "previous_text": "Earlier speech"})
        await connection.send({"audio_base_64": b64(first)})
        await connection.send({"audio_base_64": b64(second)})
        leg1.drop()
        await until(lambda: connect.await_count == 2)
        leg2.push(resumed(0))
        await until(lambda: connection._resume.live)

        assert leg2.audio() == first + second
        assert [message.get("previous_text") for message in leg2.sent] == ["Earlier speech", None]
    finally:
        await connection.close()
        patcher.stop()


@pytest.mark.asyncio
async def test_resends_previous_text_when_no_audio_followed_it_before_a_drop():
    leg1, leg2 = FakeLeg(), FakeLeg()
    connection, connect, patcher = await open_connection([leg1, leg2])
    try:
        leg1.push(started())
        await connection.send({"audio_base_64": "", "previous_text": "Earlier speech"})
        leg1.drop()
        await until(lambda: connect.await_count == 2)
        leg2.push(resumed(0))
        await until(lambda: connection._resume.live)
        await connection.send({"audio_base_64": b64(pcm(3200, 1))})

        assert [message.get("previous_text") for message in leg2.sent] == ["Earlier speech", None]
        assert leg2.sent[0]["audio_base_64"] == ""
    finally:
        await connection.close()
        patcher.stop()


@pytest.mark.asyncio
async def test_audio_sent_while_the_context_is_replayed_does_not_repeat_it():
    leg1 = FakeLeg()

    class SendsDuringReplay(FakeLeg):
        async def send(self, raw):
            await super().send(raw)
            if len(self.sent) == 1:
                await connection.send({"audio_base_64": b64(pcm(3200, 1))})

    leg2 = SendsDuringReplay()
    connection, connect, patcher = await open_connection([leg1, leg2])
    try:
        leg1.push(started())
        await connection.send({"audio_base_64": "", "previous_text": "Earlier speech"})
        leg1.drop()
        await until(lambda: connect.await_count == 2)
        leg2.push(resumed(0))
        await until(lambda: connection._resume.live)

        assert [message.get("previous_text") for message in leg2.sent] == ["Earlier speech", None]
        assert leg2.audio() == pcm(3200, 1)
    finally:
        await connection.close()
        patcher.stop()


@pytest.mark.asyncio
async def test_missed_commit_is_redecoded_once_after_the_server_rewinds():
    leg1, leg2 = FakeLeg(), FakeLeg()
    connection, connect, patcher = await open_connection([leg1, leg2])
    try:
        events = Recorder(connection)
        leg1.push(started())
        a, b, c = pcm(4000, 1), pcm(4000, 2), pcm(800, 3)
        await connection.send({"audio_base_64": b64(a)})
        await connection.commit()
        leg1.push(committed(0, "first"))
        await until(lambda: events.commits() == [(0, "first")])
        await connection.send({"audio_base_64": b64(b)})
        await connection.commit()
        await connection.send({"audio_base_64": b64(c)})
        leg1.drop()

        await until(lambda: connect.await_count == 2)
        assert headers_of(connect.call_args_list[1])["xi-resume-last-segment-index"] == "0"
        leg2.push(resumed(len(a), last={"segment_index": 0, "text": "first"}))
        await until(lambda: connection._resume.live)

        assert leg2.kinds() == ["audio", "commit", "audio"]
        assert leg2.audio() == b + c
        leg2.push(committed(1, "second"))
        leg2.push(committed(1, "second"))
        leg2.push(committed(0, "first"))
        leg2.push(committed(2, "third"))
        await until(lambda: len(events.commits()) == 3)
        assert events.commits() == [(0, "first"), (1, "second"), (2, "third")]
    finally:
        await connection.close()
        patcher.stop()


@pytest.mark.asyncio
async def test_last_committed_transcript_is_delivered_when_the_client_missed_it():
    leg1, leg2 = FakeLeg(), FakeLeg()
    connection, connect, patcher = await open_connection([leg1, leg2])
    try:
        events = Recorder(connection)
        leg1.push(started())
        a, b = pcm(4000, 1), pcm(2000, 2)
        await connection.send({"audio_base_64": b64(a)})
        await connection.commit()
        await connection.send({"audio_base_64": b64(b)})
        leg1.drop()

        await until(lambda: connect.await_count == 2)
        assert headers_of(connect.call_args_list[1])["xi-resume-last-segment-index"] == "-1"
        leg2.push(resumed(len(a), last={"segment_index": 0, "text": "first"}))
        await until(lambda: connection._resume.live)

        assert events.commits() == [(0, "first")]
        assert leg2.kinds() == ["audio"]
        assert leg2.audio() == b
    finally:
        await connection.close()
        patcher.stop()


@pytest.mark.asyncio
async def test_state_reset_continues_as_a_new_session():
    leg1, leg2, leg3 = FakeLeg(), FakeLeg(), FakeLeg()
    connection, connect, patcher = await open_connection([leg1, leg2, leg3])
    try:
        events = Recorder(connection)
        leg1.push(started())
        await connection.send({"audio_base_64": b64(pcm(1600, 1))})
        leg1.push(committed(0))
        await until(lambda: len(events.commits()) == 1)
        leg1.drop()

        await until(lambda: connect.await_count == 2)
        leg2.push({"message_type": "session_state_reset", "previous_session_id": SESSION_ID, "reason": "expired"})
        leg2.push(started(token="tok_new", session_id="sess_2"))
        await until(lambda: connection._resume.session_id == "sess_2")

        assert leg2.sent == []
        assert events.names()[-2:] == ["session_state_reset", "session_started"]
        assert events.events[-2][1]["reason"] == "expired"

        fresh = pcm(1600, 5)
        await connection.send({"audio_base_64": b64(fresh)})
        assert leg2.audio() == fresh
        leg2.push(committed(0, "new session"))
        await until(lambda: len(events.commits()) == 2)

        leg2.drop()
        await until(lambda: connect.await_count == 3)
        headers = headers_of(connect.call_args_list[2])
        assert headers["xi-session-id"] == "sess_2"
        assert headers["xi-resume-token"] == "tok_new"
        assert headers["xi-resume-last-segment-index"] == "0"
    finally:
        await connection.close()
        patcher.stop()


@pytest.mark.asyncio
async def test_without_a_resume_token_a_drop_closes_as_before():
    leg1 = FakeLeg()
    connection, connect, patcher = await open_connection([leg1])
    try:
        events = Recorder(connection)
        leg1.push(started(token=None))
        await connection.send({"audio_base_64": b64(pcm(1600, 1))})
        leg1.drop()
        await until(lambda: "close" in events.names())

        assert connect.await_count == 1
        assert events.names() == ["session_started", "error", "close"]
        assert events.events[-1][1] == {"code": 1006, "reason": None}
        with pytest.raises(ConnectionClosedError):
            await connection.send({"audio_base_64": b64(pcm(1600, 1))})
    finally:
        patcher.stop()


@pytest.mark.asyncio
async def test_gives_up_after_the_attempt_limit_and_closes():
    leg1 = FakeLeg()
    failures = [OSError("unreachable")] * resume_module.MAX_RECONNECT_ATTEMPTS
    connection, connect, patcher = await open_connection([leg1, *failures])
    try:
        events = Recorder(connection)
        leg1.push(started())
        leg1.drop()
        await until(lambda: "close" in events.names())

        assert connect.await_count == 1 + resume_module.MAX_RECONNECT_ATTEMPTS
        names = events.names()
        assert names.count("reconnecting") == resume_module.MAX_RECONNECT_ATTEMPTS
        assert names[-2:] == ["error", "close"]
        assert events.events[-1][1]["code"] == 1006
        with pytest.raises(ConnectionClosedError):
            await connection.send({"audio_base_64": b64(pcm(1600, 1))})
    finally:
        patcher.stop()


@pytest.mark.asyncio
async def test_gives_up_when_the_resume_window_has_passed(monkeypatch):
    monkeypatch.setattr(resume_module, "RESUME_WINDOW_SECONDS", 0.05)
    monkeypatch.setattr(resume_module, "reconnect_delay", lambda attempt: 0.02)
    leg1 = FakeLeg()
    connection, connect, patcher = await open_connection([leg1] + [OSError("unreachable")] * 10)
    try:
        events = Recorder(connection)
        leg1.push(started())
        leg1.drop()
        await until(lambda: "close" in events.names())
        assert 1 <= events.names().count("reconnecting") < 4
    finally:
        patcher.stop()


@pytest.mark.asyncio
async def test_refused_credentials_stop_resuming_at_once():
    from websockets.datastructures import Headers
    from websockets.exceptions import InvalidStatus
    from websockets.http11 import Response

    leg1 = FakeLeg()
    refused = InvalidStatus(Response(401, "Unauthorized", Headers()))
    connection, connect, patcher = await open_connection([leg1, refused])
    try:
        events = Recorder(connection)
        leg1.push(started())
        leg1.drop()
        await until(lambda: "close" in events.names())
        assert connect.await_count == 2
        assert events.names().count("reconnecting") == 1
    finally:
        patcher.stop()


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "ending",
    [
        "client_close",
        "server_error",
        "server_error_then_drop",
        "normal_server_close",
        "resumed_elsewhere",
        "other_reason",
    ],
)
async def test_final_closes_are_not_resumed(ending):
    leg1 = FakeLeg()
    connection, connect, patcher = await open_connection([leg1, FakeLeg()])
    try:
        events = Recorder(connection)
        leg1.push(started())
        await until(lambda: connection._resume.resumable)
        if ending == "client_close":
            await connection.close()
        elif ending in ("server_error", "server_error_then_drop"):
            leg1.push({"message_type": "quota_exceeded", "error": "quota"})
            leg1.drop(code=1008 if ending == "server_error" else 1006)
        elif ending == "normal_server_close":
            await leg1.close(1000, "")
        elif ending == "resumed_elsewhere":
            leg1.drop(code=1006, reason="session_resumed_elsewhere")
        else:
            leg1.drop(code=1011, reason="some_new_reason")
        await until(lambda: "close" in events.names())
        await asyncio.sleep(0.02)
        assert connect.await_count == 1
        assert "reconnecting" not in events.names()
    finally:
        patcher.stop()


@pytest.mark.asyncio
async def test_resume_off_leaves_the_url_and_drops_unchanged():
    leg1 = FakeLeg()
    connection, connect, patcher = await open_connection([leg1, FakeLeg()], session_resume=None)
    try:
        events = Recorder(connection)
        assert "enable_session_resume" not in connect.call_args.args[0]
        leg1.push(started())
        leg1.drop()
        await until(lambda: "close" in events.names())
        assert connect.await_count == 1
        assert events.names() == ["session_started", "error", "close"]
    finally:
        patcher.stop()


@pytest.mark.asyncio
async def test_resume_position_outside_the_buffer_starts_a_new_session():
    leg1, leg2, leg3 = FakeLeg(), FakeLeg(), FakeLeg()
    connection, connect, patcher = await open_connection([leg1, leg2, OSError("down"), leg3])
    try:
        events = Recorder(connection)
        leg1.push(started())
        await connection.send({"audio_base_64": b64(pcm(1600, 1))})
        leg1.drop()
        await until(lambda: connect.await_count == 2)
        outage = pcm(800, 7)
        await connection.send({"audio_base_64": b64(outage)})
        await connection.commit()

        leg2.push(resumed(10 * 3200, last={"segment_index": 0, "text": "text 0"}))
        await until(lambda: connect.await_count == 4)
        assert leg2.closed and leg2.sent == []
        assert headers_of(connect.call_args_list[2]) == {"xi-api-key": "test-key"}
        assert headers_of(connect.call_args_list[3]) == {"xi-api-key": "test-key"}

        leg3.push(started(token="tok_new", session_id="sess_new"))
        await until(lambda: connection._resume.live)
        assert leg3.audio() == outage
        assert leg3.kinds() == ["audio", "commit"]
        assert events.names() == [
            "session_started",
            "reconnecting",
            "committed_transcript",
            "session_state_reset",
            "reconnecting",
            "session_started",
        ]
        assert events.commits() == [(0, "text 0")]
        assert events.events[3][1] == {
            "message_type": "session_state_reset",
            "previous_session_id": SESSION_ID,
            "reason": "audio_unavailable",
        }
        assert events.events[4][1]["session_id"] is None
        assert connection._resume.session_id == "sess_new" and connection._resume.resumable
    finally:
        await connection.close()
        patcher.stop()


def test_sent_audio_forgets_only_what_no_resume_can_ask_for():
    audio = resume_module.SentAudio(RATE, 2)
    audio.add_audio(b"\x01\x00" * 100, now=0.0)
    audio.add_commit()
    audio.add_audio(b"\x02\x00" * 100, now=100.0)
    audio.forget_sent_before(50.0)
    assert audio.start == 200
    assert audio.holds(200) and not audio.holds(199)

    cursor = audio.cursor_at(250)
    piece = audio.take(cursor, 64, now=200.0)
    assert piece == b"\x02\x00" * 32
    assert audio.take(cursor, 1000, now=200.0) == b"\x02\x00" * 43
    assert audio.take(cursor, 1000, now=200.0) is None


@pytest.mark.asyncio
async def test_reset_sends_the_audio_from_the_outage_to_the_new_session():
    leg1, leg2 = FakeLeg(), FakeLeg()
    connection, connect, patcher = await open_connection([leg1, leg2])
    try:
        events = Recorder(connection)
        leg1.push(started())
        await connection.send({"audio_base_64": b64(pcm(1600, 1))})
        leg1.drop()
        await until(lambda: connect.await_count == 2)
        outage = pcm(1600, 7)
        await connection.send({"audio_base_64": b64(outage)})
        await connection.commit()
        leg2.push({"message_type": "session_state_reset", "previous_session_id": SESSION_ID, "reason": "expired"})
        await until(lambda: connection._resume.live)
        assert leg2.audio() == outage
        assert leg2.kinds() == ["audio", "commit"]
        assert "session_state_reset" in events.names()
    finally:
        await connection.close()
        patcher.stop()


@pytest.mark.asyncio
async def test_plain_session_started_on_reconnect_continues_without_resume():
    leg1, leg2 = FakeLeg(), FakeLeg()
    connection, connect, patcher = await open_connection([leg1, leg2])
    try:
        events = Recorder(connection)
        leg1.push(started())
        await until(lambda: connection._resume.resumable)
        leg1.drop()
        await until(lambda: connect.await_count == 2)
        outage = pcm(800, 3)
        await connection.send({"audio_base_64": b64(outage)})
        leg2.push(started(token=None, session_id="sess_plain"))
        await until(lambda: not connection._resume.enabled)
        assert leg2.audio() == outage
        assert events.names()[-2:] == ["session_state_reset", "session_started"]
        assert events.events[-2][1]["reason"] == "not_resumed"
        later = pcm(800, 4)
        await connection.send({"audio_base_64": b64(later)})
        assert leg2.audio() == outage + later
    finally:
        await connection.close()
        patcher.stop()


@pytest.mark.asyncio
async def test_resumes_that_make_no_progress_share_one_attempt_budget(monkeypatch):
    monkeypatch.setattr(resume_module, "MAX_RECONNECT_ATTEMPTS", 3)
    leg1 = FakeLeg()
    flapping = [FakeLeg() for _ in range(5)]
    connection, connect, patcher = await open_connection([leg1, *flapping])
    try:
        events = Recorder(connection)
        leg1.push(started())
        leg1.drop()
        for leg in flapping:
            leg.push(resumed(0, token="tok_1"))
            leg.drop()
        await until(lambda: "close" in events.names())
        assert connect.await_count == 1 + 3
        assert events.names().count("reconnecting") == 3
        assert [e[1]["attempt"] for e in events.events if e[0] == "reconnecting"] == [1, 2, 3]
    finally:
        patcher.stop()


@pytest.mark.asyncio
async def test_a_new_commit_restores_the_attempt_budget(monkeypatch):
    monkeypatch.setattr(resume_module, "MAX_RECONNECT_ATTEMPTS", 1)
    leg1, leg2, leg3 = FakeLeg(), FakeLeg(), FakeLeg()
    connection, connect, patcher = await open_connection([leg1, leg2, leg3])
    try:
        events = Recorder(connection)
        leg1.push(started())
        leg1.drop()
        await until(lambda: connect.await_count == 2)
        leg2.push(resumed(0, token="tok_1"))
        leg2.push(committed(0))
        await until(lambda: len(events.commits()) == 1)
        leg2.drop()
        await until(lambda: connect.await_count == 3)
        leg3.push(resumed(0, token="tok_1"))
        await until(lambda: events.names().count("session_resumed") == 2)
    finally:
        await connection.close()
        patcher.stop()


@pytest.mark.asyncio
async def test_input_error_immediately_before_a_drop_allows_resume():
    leg1, leg2 = FakeLeg(), FakeLeg()
    connection, connect, patcher = await open_connection([leg1, leg2])
    try:
        events = Recorder(connection)
        leg1.push(started())
        leg1.push({"message_type": "input_error", "error": "bad chunk"})
        leg1.drop(code=1006)
        leg2.push(resumed(0))
        await until(lambda: "session_resumed" in events.names() or "close" in events.names())

        assert events.names() == ["session_started", "error", "reconnecting", "session_resumed"]
        headers = headers_of(connect.call_args_list[1])
        assert headers["xi-session-id"] == SESSION_ID
        assert headers["xi-resume-token"] == "tok_1"
        assert headers["xi-resume-last-segment-index"] == "-1"
    finally:
        await connection.close()
        patcher.stop()


@pytest.mark.asyncio
async def test_an_earlier_non_fatal_error_does_not_block_resume():
    leg1, leg2 = FakeLeg(), FakeLeg()
    connection, connect, patcher = await open_connection([leg1, leg2])
    try:
        events = Recorder(connection)
        leg1.push(started())
        leg1.push({"message_type": "input_error", "error": "bad chunk"})
        leg1.push({"message_type": "partial_transcript", "text": "hi"})
        await until(lambda: "error" in events.names())
        await asyncio.sleep(0.02)
        leg1.drop()
        await until(lambda: connect.await_count == 2)
    finally:
        await connection.close()
        patcher.stop()


@pytest.mark.asyncio
async def test_transient_refusal_during_the_handshake_is_retried():
    leg1, busy, leg3 = FakeLeg(), FakeLeg(), FakeLeg()
    connection, connect, patcher = await open_connection([leg1, busy, leg3])
    try:
        events = Recorder(connection)
        leg1.push(started())
        busy.push({"message_type": "rate_limited", "error": "slow down"})
        leg3.push(resumed(0))
        leg1.drop()
        await until(lambda: "session_resumed" in events.names())
        assert connect.await_count == 3
        assert busy.closed
        assert "error" not in events.names()
    finally:
        await connection.close()
        patcher.stop()


@pytest.mark.asyncio
async def test_close_during_reconnect_stops_resuming():
    leg1, leg2 = FakeLeg(), FakeLeg()
    connection, connect, patcher = await open_connection([leg1, leg2, FakeLeg()])
    try:
        events = Recorder(connection)
        leg1.push(started())
        leg1.drop()
        await until(lambda: connect.await_count == 2)
        await connection.close()
        await asyncio.sleep(0.02)
        assert leg2.closed
        assert connect.await_count == 2
        assert events.names().count("close") == 1
    finally:
        patcher.stop()


def test_replay_reports_audio_dropped_under_its_cursor(monkeypatch):
    monkeypatch.setattr(resume_module, "MAX_BUFFERED_SECONDS", 0.01)
    audio = resume_module.SentAudio(RATE, 2)
    audio.add_audio(pcm(100, 1), now=0.0)
    cursor = audio.cursor_at(0)
    audio.add_audio(pcm(160, 2), now=0.0)
    assert audio.take(cursor, 1000, now=0.0) is resume_module.OVERFLOW
