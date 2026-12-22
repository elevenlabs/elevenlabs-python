"""Session resume for realtime speech-to-text, against scripted websocket legs."""

import asyncio
import base64
import json
from unittest.mock import AsyncMock, Mock, patch
from urllib.parse import parse_qsl, urlparse

import pytest
from websockets.exceptions import ConnectionClosedError, ConnectionClosedOK
from websockets.protocol import State

from elevenlabs.realtime import resume as resume_module
from elevenlabs.realtime.connection import RealtimeEvents
from elevenlabs.realtime.scribe import AudioFormat, CommitStrategy, ScribeRealtime

RATE = 16000
SESSION_ID = "sess_1"
FOLLOW_UPS = (
    "edited_transcript",
    "committed_transcript_entities",
    "committed_transcript_with_timestamps",
    "redacted_transcript",
)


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


def diarized(index, text=None):
    return {"message_type": "diarized_transcript", "segment_index": index, "text": text or f"text {index}", "words": []}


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
    speed = resume_module.REPLAY_SPEED
    monkeypatch.setattr(resume_module, "REPLAY_SPEED", 1e9)
    return speed


async def open_connection(
    legs,
    session_resume=True,
    commit_strategy=CommitStrategy.MANUAL,
    audio_format=AudioFormat.PCM_16000,
    diarize=None,
):
    connect = AsyncMock(side_effect=legs)
    patcher = patch("elevenlabs.realtime.scribe.websocket_connect", connect)
    patcher.start()
    options = {
        "model_id": "scribe_v2_realtime",
        "audio_format": audio_format,
        "sample_rate": RATE,
        "commit_strategy": commit_strategy,
    }
    if session_resume is not None:
        options["session_resume"] = session_resume
    if diarize is not None:
        options["diarize"] = diarize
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
        a, b, c = pcm(4000, 1), pcm(4800, 2), pcm(800, 3)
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

        assert leg2.kinds() == ["audio", "audio", "commit", "audio"]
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
async def test_with_diarize_a_drop_before_a_commits_speakers_resumes_before_that_commit():
    leg1, leg2, leg3 = FakeLeg(), FakeLeg(), FakeLeg()
    connection, connect, patcher = await open_connection([leg1, leg2, leg3], diarize=True)
    try:
        events = Recorder(connection)
        speakers = []
        texts = []
        connection.on(RealtimeEvents.DIARIZED_TRANSCRIPT, lambda data: speakers.append(data["segment_index"]))
        connection.on(RealtimeEvents.DIARIZED_TRANSCRIPT, lambda data: texts.append(data["text"]))
        leg1.push(started())
        assert ("diarize", "true") in parse_qsl(urlparse(connect.call_args_list[0].args[0]).query)
        a, b, c = pcm(4000, 1), pcm(4800, 2), pcm(800, 3)
        await connection.send({"audio_base_64": b64(a)})
        await connection.commit()
        await connection.send({"audio_base_64": b64(b)})
        await connection.commit()
        await connection.send({"audio_base_64": b64(c)})
        leg1.push(committed(0, "first"))
        leg1.push(diarized(0, "first"))
        leg1.push(committed(1, "second"))
        await until(lambda: len(events.commits()) == 2 and speakers == [0])
        leg1.drop()

        await until(lambda: connect.await_count == 2)
        assert headers_of(connect.call_args_list[1])["xi-resume-last-segment-index"] == "0"
        leg2.push(resumed(len(a), last={"segment_index": 0, "text": "first"}))
        await until(lambda: connection._resume.live)

        assert leg2.kinds() == ["audio", "commit", "audio"]
        assert leg2.audio() == b + c
        # The second pass over commit 1's audio can decode it differently.
        leg2.push(committed(1, "second again"))
        leg2.push(diarized(1, "second again"))
        leg2.push(committed(2, "third"))
        leg2.push(diarized(2, "third"))
        await until(lambda: speakers == [0, 1, 2])
        assert events.commits() == [(0, "first"), (1, "second"), (2, "third")]
        assert texts == ["first", "second again", "third"]

        leg2.drop()
        await until(lambda: connect.await_count == 3)
        assert headers_of(connect.call_args_list[2])["xi-resume-last-segment-index"] == "2"
    finally:
        await connection.close()
        patcher.stop()


@pytest.mark.asyncio
@pytest.mark.parametrize("speakers_arrived", [False, True])
async def test_with_diarize_a_commits_audio_is_kept_until_its_speakers_arrive(speakers_arrived, monkeypatch):
    clock = [0.0]
    monkeypatch.setattr("elevenlabs.realtime.connection.time", Mock(monotonic=lambda: clock[0]))
    leg1, leg2 = FakeLeg(), FakeLeg()
    connection, connect, patcher = await open_connection([leg1, leg2], diarize=True)
    try:
        events = Recorder(connection)
        leg1.push(started())
        second = pcm(RATE, 1)
        for i in range(70):
            clock[0] = float(i)
            await connection.send({"audio_base_64": b64(second)})
        clock[0] = 70.0
        leg1.push(committed(0))
        if speakers_arrived:
            leg1.push(diarized(0))
        await until(lambda: len(events.commits()) == 1)
        await asyncio.sleep(0.01)
        assert connection._resume.audio.start == (len(second) * 10 if speakers_arrived else 0)
    finally:
        await connection.close()
        patcher.stop()


@pytest.mark.asyncio
async def test_with_diarize_audio_is_resent_in_two_second_pieces():
    leg1, leg2 = FakeLeg(), FakeLeg()
    connection, connect, patcher = await open_connection([leg1, leg2], diarize=True)
    try:
        leg1.push(started())
        audio = pcm(40000, 1)
        await connection.send({"audio_base_64": b64(audio)})
        await connection.commit()
        leg1.drop()
        await until(lambda: connect.await_count == 2)
        leg2.push(resumed(0))
        await until(lambda: connection._resume.live)
        sizes = [len(base64.b64decode(m["audio_base_64"])) for m in leg2.sent if not m["commit"]]
        assert sizes == [2 * RATE * 2, len(audio) - 2 * RATE * 2]
        assert leg2.kinds() == ["audio", "audio", "commit"]
        assert leg2.audio() == audio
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
        details = []
        connection.on("diarized_transcript", details.append)
        leg1.push(started())
        for _ in range(2):
            leg1.push({"message_type": "diarized_transcript", "segment_index": 0})
        leg1.drop()
        await until(lambda: "close" in events.names())
        assert connect.await_count == 1
        assert events.names() == ["session_started", "error", "close"]
        assert len(details) == 2
    finally:
        patcher.stop()


@pytest.mark.asyncio
async def test_url_stream_reports_send_failure_after_socket_closes_with_resume_off():
    leg = FakeLeg()
    connection, _, patcher = await open_connection([leg], session_resume=False)
    try:
        events = Recorder(connection)
        leg.push(started(token=None))
        await leg.close()
        await until(lambda: "close" in events.names())
        process = connection.ffmpeg_process = Mock()
        process.stdout.read.side_effect = [pcm(500, 1), b""]
        await ScribeRealtime(api_key="test-key")._stream_ffmpeg_to_websocket(connection)
        assert events.names() == ["session_started", "close", "error"]
        assert events.events[-1][1]["error"].startswith("Failed to send audio: ")
    finally:
        await connection.close()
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
        outage = pcm(4800, 7)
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
        assert leg3.kinds() == ["audio", "audio", "commit"]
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
        outage = pcm(4800, 7)
        await connection.send({"audio_base_64": b64(outage)})
        await connection.commit()
        leg2.push({"message_type": "session_state_reset", "previous_session_id": SESSION_ID, "reason": "expired"})
        await until(lambda: connection._resume.live)
        assert leg2.audio() == outage
        assert leg2.kinds() == ["audio", "audio", "commit"]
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


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "audio_format, bytes_per_second", [(AudioFormat.PCM_16000, 32000), (AudioFormat.ULAW_8000, 8000)]
)
async def test_replay_paces_each_piece_on_the_session_timeline(
    audio_format, bytes_per_second, fast_resume, monkeypatch
):
    monkeypatch.setattr(resume_module, "REPLAY_SPEED", fast_resume)
    first, second = FakeLeg(), FakeLeg()
    connection, connect, patcher = await open_connection([first, second], audio_format=audio_format)
    try:
        first.push(started())
        await connection.send({"audio_base_64": b64(pcm(5000, 1))})
        await connection.commit()
        first.drop()
        await until(lambda: connect.await_count == 2)
        delays = []

        async def during_sleep(delay):
            delays.append(delay)
            if len(delays) == 1:
                await connection.send({"audio_base_64": b64(pcm(400, 2))})

        with patch("elevenlabs.realtime.connection.asyncio", wraps=asyncio) as scheduler:
            scheduler.sleep = during_sleep
            second.push(resumed(0))
            await until(lambda: connection._resume.live)
        assert delays == pytest.approx([size / bytes_per_second / 8 for size in (8192, 1808, 800)])
        assert second.kinds() == ["audio", "audio", "commit", "audio"]
        assert second.audio() == pcm(5000, 1) + pcm(400, 2)
    finally:
        await connection.close()
        patcher.stop()


@pytest.mark.asyncio
@pytest.mark.parametrize("reset", [False, True])
async def test_replay_skips_short_commits_and_carries_their_audio(reset):
    first, second = FakeLeg(), FakeLeg()
    connection, connect, patcher = await open_connection([first, second])
    try:
        first.push(started())
        if reset:
            first.drop()
            await until(lambda: connect.await_count == 2)
        else:
            await connection.send({"audio_base_64": b64(pcm(4800, 1))})
        for samples in (4799, 1, 1600, 3200):
            await connection.send({"audio_base_64": b64(pcm(samples, 2))})
            await connection.commit()
        if reset:
            second.push(started(session_id="sess_2"))
        else:
            first.drop()
            await until(lambda: connect.await_count == 2)
            second.push(resumed(9600))
        await until(lambda: connection._resume.live)
        assert second.audio() == pcm(9600, 2)
        assert second.kinds() == ["audio", "audio", "audio", "commit", "audio", "audio", "commit"]
        await connection.commit()
        assert second.kinds()[-2:] == ["commit", "commit"]
    finally:
        await connection.close()
        patcher.stop()


@pytest.mark.asyncio
@pytest.mark.parametrize("reset", [False, True])
async def test_first_live_commit_counts_replayed_and_live_audio(reset):
    first, second = FakeLeg(), FakeLeg()
    connection, connect, patcher = await open_connection([first, second])
    try:
        first.push(started())
        await connection.send({"audio_base_64": b64(pcm(1600, 1))})
        if not reset:
            await connection.send({"audio_base_64": b64(pcm(3200, 2))})
        first.drop()
        await until(lambda: connect.await_count == 2)
        if reset:
            await connection.send({"audio_base_64": b64(pcm(3200, 2))})
            second.push(started(session_id="sess_2"))
        else:
            second.push(resumed(3200))
        await until(lambda: connection._resume.live)
        await connection.commit()
        assert second.kinds() == ["audio"]
        await connection.send({"audio_base_64": b64(pcm(1600, 3))})
        await connection.commit()
        await connection.send({"audio_base_64": b64(pcm(1600, 4))})
        await connection.commit()
        assert second.kinds() == ["audio", "audio", "commit", "audio", "commit"]
        assert second.audio() == pcm(3200, 2) + pcm(1600, 3) + pcm(1600, 4)
    finally:
        await connection.close()
        patcher.stop()


@pytest.mark.asyncio
async def test_first_commit_after_a_reset_is_held_before_the_new_session_starts():
    first, second = FakeLeg(), FakeLeg()
    connection, connect, patcher = await open_connection([first, second])
    try:
        first.push(started())
        first.drop()
        await until(lambda: connect.await_count == 2)
        second.push({"message_type": "session_state_reset", "previous_session_id": SESSION_ID, "reason": "expired"})
        await until(lambda: connection._resume.live)
        await connection.send({"audio_base_64": b64(pcm(1600, 1))})
        await connection.commit()
        assert second.kinds() == ["audio"]
        second.push(started(session_id="sess_2"))
        await connection.send({"audio_base_64": b64(pcm(3200, 2))})
        await connection.commit()
        assert second.kinds() == ["audio", "audio", "commit"]
    finally:
        await connection.close()
        patcher.stop()


@pytest.mark.asyncio
@pytest.mark.parametrize("outcome", ["resume", "reset", "close", "give_up"])
async def test_url_stream_waits_for_live_or_stops(outcome, monkeypatch):
    monkeypatch.setattr(resume_module, "MAX_RECONNECT_ATTEMPTS", 1)
    first, second = FakeLeg(), FakeLeg()
    connection, connect, patcher = await open_connection([first, second])
    stream = None
    try:
        first.push(started())
        first.drop()
        await until(lambda: connect.await_count == 2)
        held = pcm(400, 1)
        if outcome != "reset":
            await connection.send({"audio_base_64": b64(held)})
        process = connection.ffmpeg_process = Mock()
        process.stdout.read.side_effect = [pcm(500, 2), b""]
        scribe = ScribeRealtime(api_key="test-key")
        stream = asyncio.create_task(scribe._stream_ffmpeg_to_websocket(connection))
        await asyncio.sleep(0.02)
        process.stdout.read.assert_not_called()

        if outcome == "close":
            await connection.close()
        elif outcome == "give_up":
            second.drop()
        elif outcome == "reset":
            second.push({"message_type": "session_state_reset", "reason": "expired"})
            await until(lambda: connection._resume.live)
            process.stdout.read.assert_not_called()
            second.push(started(session_id="sess_2"))
        else:
            release = asyncio.Event()

            async def blocked_send(raw):
                await release.wait()
                await FakeLeg.send(second, raw)

            second.send = blocked_send
            second.push(resumed(0))
            await until(lambda: connection._replay_task is not None)
            process.stdout.read.assert_not_called()
            release.set()
        await asyncio.wait_for(stream, 1)
        if outcome in ("close", "give_up"):
            process.stdout.read.assert_not_called()
        else:
            expected = held if outcome == "resume" else b""
            assert second.audio() == expected + pcm(500, 2)
    finally:
        await connection.close()
        if stream:
            await asyncio.wait_for(stream, 1)
        patcher.stop()


def follow_ups(text):
    return [{"message_type": kind, "text": text} for kind in FOLLOW_UPS]


def tagged_follow_ups(text, tag):
    return [{**message, "tag": tag} for message in follow_ups(text)]


@pytest.mark.asyncio
async def test_follow_ups_can_arrive_after_the_next_commit():
    leg = FakeLeg()
    connection, _, patcher = await open_connection([leg])
    try:
        received = []
        for kind in FOLLOW_UPS:
            connection.on(kind, received.append)
        leg.push(started())
        leg.push(committed(0))
        leg.push(committed(1))
        messages = follow_ups("text 0") + follow_ups("text 1")
        for message in messages:
            leg.push(message)
        await leg.close()
        await connection._message_task
        assert received == messages
    finally:
        await connection.close()
        patcher.stop()


@pytest.mark.asyncio
@pytest.mark.parametrize(
    "before_drop, repeated, after_resume, expected",
    [
        pytest.param(
            [committed(0), committed(1), *follow_ups("text 0")],
            committed(0),
            follow_ups("text 0"),
            follow_ups("text 0"),
            id="repeat",
        ),
        pytest.param(
            [committed(0), committed(1), *follow_ups("text 0")],
            committed(1),
            follow_ups("text 1"),
            follow_ups("text 0") + follow_ups("text 1"),
            id="missing-original",
        ),
        pytest.param(
            [committed(0, "hello"), *follow_ups("hello"), committed(1, "hello")],
            committed(0, "hello"),
            follow_ups("hello") * 2,
            follow_ups("hello") * 2,
            id="identical-text",
        ),
        pytest.param(
            [committed(0, "hello"), *tagged_follow_ups("hello", 0), committed(1, "hello")],
            committed(0, "hello"),
            tagged_follow_ups("hello", 1) + tagged_follow_ups("hello", 0),
            tagged_follow_ups("hello", 0) + tagged_follow_ups("hello", 1) + tagged_follow_ups("hello", 0),
            id="identical-text-late-follow-up",
        ),
        pytest.param(
            [committed(0, "hello"), *tagged_follow_ups("hello", 0), committed(1, "hello")],
            committed(0, "hello"),
            tagged_follow_ups("hello", 0) + tagged_follow_ups("hello", 1),
            tagged_follow_ups("hello", 0) + tagged_follow_ups("hello", 1),
            id="identical-text-repeat-first",
        ),
        pytest.param(
            [committed(0, "Yes."), *follow_ups("Yes.")],
            committed(0, "Yes."),
            [committed(1, "No."), *follow_ups("No."), committed(2, "Yes."), *follow_ups("Yes.")],
            follow_ups("Yes.") + follow_ups("No.") + follow_ups("Yes."),
            id="repeat-without-follow-ups-expires",
        ),
    ],
)
async def test_repeated_commit_suppresses_only_one_delivered_copy_per_type(
    before_drop, repeated, after_resume, expected
):
    first, second = FakeLeg(), FakeLeg()
    connection, _, patcher = await open_connection([first, second])
    try:
        received = []
        for kind in FOLLOW_UPS:
            connection.on(kind, received.append)
        first.push(started())
        for message in before_drop:
            first.push(message)
        first.drop()
        second.push(resumed(0))
        second.push(repeated)
        for message in after_resume:
            second.push(message)
        await second.close()
        await connection._message_task
        assert received == expected
    finally:
        await connection.close()
        patcher.stop()


@pytest.mark.asyncio
async def test_a_follow_up_settles_every_waiting_repeat():
    first, second = FakeLeg(), FakeLeg()
    connection, _, patcher = await open_connection([first, second])
    try:
        received = []
        for kind in FOLLOW_UPS:
            connection.on(kind, received.append)
        first.push(started())
        for message in [committed(0, "A"), *follow_ups("A"), committed(1, "B"), *follow_ups("B")]:
            first.push(message)
        first.drop()
        second.push(resumed(0))
        for message in [committed(0, "A"), committed(1, "B"), committed(2, "X"), *follow_ups("X")]:
            second.push(message)
        for message in [committed(3, "B"), *follow_ups("B")]:
            second.push(message)
        await second.close()
        await connection._message_task
        assert received == follow_ups("A") + follow_ups("B") + follow_ups("X") + follow_ups("B")
    finally:
        await connection.close()
        patcher.stop()


@pytest.mark.asyncio
async def test_last_committed_transcript_already_received_does_not_drop_follow_ups():
    first, second = FakeLeg(), FakeLeg()
    connection, _, patcher = await open_connection([first, second])
    try:
        received = []
        for kind in FOLLOW_UPS:
            connection.on(kind, received.append)
        first.push(started())
        first.push(committed(0, "hello"))
        for message in follow_ups("hello"):
            first.push(message)
        first.drop()
        second.push(resumed(0, last={"segment_index": 0, "text": "hello"}))
        second.push(committed(1, "hello"))
        for message in follow_ups("hello"):
            second.push(message)
        await second.close()
        await connection._message_task
        assert received == follow_ups("hello") * 2
    finally:
        await connection.close()
        patcher.stop()


@pytest.mark.asyncio
async def test_follow_ups_with_different_text_and_diarized_transcripts_across_reset():
    first, second, third = FakeLeg(), FakeLeg(), FakeLeg()
    connection, connect, patcher = await open_connection([first, second, third])
    try:
        received = []
        for kind in ["edited_transcript", "diarized_transcript"]:
            connection.on(kind, lambda data: received.append(data["text"]))

        first.push(started())
        first.push(committed(0))
        first.push({"message_type": "edited_transcript", "text": "edited"})
        first.push(committed(1))
        first.push({"message_type": "edited_transcript", "text": "text 1"})
        first.push({"message_type": "diarized_transcript", "segment_index": 0, "text": "original"})
        first.drop()
        second.push(resumed(0))
        second.push(committed(0))
        second.push({"message_type": "edited_transcript", "text": "edited"})
        second.push({"message_type": "diarized_transcript", "segment_index": 0, "text": "duplicate"})
        second.push({"message_type": "diarized_transcript", "segment_index": 1, "text": "next"})
        second.push(committed(1))
        second.drop()
        third.push(started(session_id="sess_2"))
        third.push(committed(0, "text 1"))
        third.push(committed(0, "text 1"))
        third.push({"message_type": "edited_transcript", "text": "text 1"})
        third.push({"message_type": "diarized_transcript", "segment_index": 0, "text": "fresh"})
        await third.close()
        await connection._message_task
        assert received == ["edited", "text 1", "original", "edited", "next", "text 1", "fresh"]
    finally:
        await connection.close()
        patcher.stop()


@pytest.mark.asyncio
async def test_per_commit_delivery_history_evicts_the_oldest_key():
    leg = FakeLeg()
    connection, _, patcher = await open_connection([leg])
    try:
        received = []
        connection.on("diarized_transcript", lambda data: received.append(data["segment_index"]))
        leg.push(started())
        for index in [*range(257), 1, 0]:
            leg.push({"message_type": "diarized_transcript", "segment_index": index})
        await until(lambda: received and received[-1] == 0 and len(received) > 1)
        assert received == [*range(257), 0]
    finally:
        await connection.close()
        patcher.stop()


@pytest.mark.asyncio
@pytest.mark.parametrize("failure", ["budget", "window", "refused", "server_error"])
async def test_giving_up_reports_one_resume_error_before_close(failure, monkeypatch):
    from websockets.datastructures import Headers
    from websockets.exceptions import InvalidStatus
    from websockets.http11 import Response

    first = FakeLeg()
    next_leg = OSError("unavailable")
    monkeypatch.setattr(resume_module, "MAX_RECONNECT_ATTEMPTS", 1)
    if failure == "window":
        monkeypatch.setattr(resume_module, "MAX_RECONNECT_ATTEMPTS", 2)
        monkeypatch.setattr(resume_module, "reconnect_delay", lambda attempt: 0 if attempt == 1 else 601)
    elif failure == "refused":
        next_leg = InvalidStatus(Response(401, "Unauthorized", Headers()))
    elif failure == "server_error":
        next_leg = FakeLeg()
        next_leg.push({"message_type": "auth_error", "error": "denied"})
    connection, _, patcher = await open_connection([first, next_leg])
    try:
        events = Recorder(connection)
        first.push(started())
        if failure == "server_error":
            first.drop()
        else:
            await first.close(1001)
        await until(lambda: "close" in events.names())
        assert events.names() == ["session_started", "reconnecting", "error", "close"]
        assert "could not resume" in events.events[-2][1]["error"].lower()
        if failure == "server_error":
            assert events.events[-2][1]["error"].endswith(": denied")
    finally:
        patcher.stop()


@pytest.mark.asyncio
@pytest.mark.parametrize("during_outage", [False, True])
async def test_reset_after_a_dropped_replay_keeps_only_the_unsent_suffix(during_outage):
    first, second, third = FakeLeg(), FakeLeg(), FakeLeg()
    connection, connect, patcher = await open_connection([first, second, third])
    try:
        first.push(started())
        await connection.send({"audio_base_64": b64(pcm(1600, 1))})
        if during_outage:
            first.drop()
            await until(lambda: connect.await_count == 2)
        await connection.send({"audio_base_64": b64(pcm(4096, 2) + pcm(5000, 3))})
        await connection.commit()
        if not during_outage:
            first.drop()
            await until(lambda: connect.await_count == 2)

        async def drop_after_one_piece(raw):
            await FakeLeg.send(second, raw)
            second.drop()

        second.send = drop_after_one_piece
        second.push(resumed(3200))
        await until(lambda: connect.await_count == 3)
        third.push(started(session_id="sess_3"))
        await until(lambda: connection._resume.live)
        assert second.audio() == pcm(4096, 2)
        assert third.audio() == pcm(5000, 3)
        assert third.kinds()[-1] == "commit"
    finally:
        await connection.close()
        patcher.stop()


@pytest.mark.asyncio
async def test_with_diarize_a_reset_after_a_dropped_replay_gets_no_audio_from_before_the_drop():
    first, second, third = FakeLeg(), FakeLeg(), FakeLeg()
    connection, connect, patcher = await open_connection([first, second, third], diarize=True)
    try:
        events = Recorder(connection)
        first.push(started())
        for samples, fill in ((1600, 1), (4096, 2), (2000, 3)):
            await connection.send({"audio_base_64": b64(pcm(samples, fill))})
            await connection.commit()
        first.push(committed(0))
        first.push(diarized(0))
        first.push(committed(1))
        first.push(committed(2))
        await until(lambda: len(events.commits()) == 3)
        first.drop()
        await until(lambda: connect.await_count == 2)
        await connection.send({"audio_base_64": b64(pcm(1200, 4))})

        async def drop_after_one_piece(raw):
            await FakeLeg.send(second, raw)
            second.drop()

        second.send = drop_after_one_piece
        second.push(resumed(3200, last={"segment_index": 0, "text": "text 0"}))
        await until(lambda: connect.await_count == 3)
        third.push(started(session_id="sess_3"))
        await until(lambda: connection._resume.live)
        assert second.audio() == pcm(4096, 2)
        assert third.audio() == pcm(1200, 4)
        assert "commit" not in third.kinds()
    finally:
        await connection.close()
        patcher.stop()


@pytest.mark.asyncio
async def test_tokenless_replay_rejects_audio_while_the_socket_is_closing():
    first, second = FakeLeg(), FakeLeg()
    connection, connect, patcher = await open_connection([first, second])
    try:
        first.push(started())
        first.drop()
        await until(lambda: connect.await_count == 2)
        await connection.send({"audio_base_64": b64(pcm(100, 1))})
        sending = asyncio.Event()

        async def blocked_send(raw):
            sending.set()
            await asyncio.Event().wait()

        second.send = blocked_send
        second.push(started(token=None, session_id="sess_2"))
        await asyncio.wait_for(sending.wait(), 1)
        second.state = State.CLOSING
        with pytest.raises(RuntimeError, match="WebSocket is not connected"):
            await connection.send({"audio_base_64": b64(pcm(100, 2))})
        with pytest.raises(RuntimeError, match="WebSocket is not connected"):
            await connection.commit()
    finally:
        await connection.close()
        patcher.stop()
