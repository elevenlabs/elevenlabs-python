"""Regression test for #991: a JSON frame that is not an object must not stop the stream."""

import asyncio
import json

from elevenlabs.realtime.connection import RealtimeConnection, RealtimeEvents


class FakeWebSocket:
    """A socket that hands the frames over and then ends."""

    close_code = 1000
    close_reason = "normal closure"

    def __init__(self, frames):
        self.frames = frames

    def __aiter__(self):
        async def _frames():
            for frame in self.frames:
                yield frame

        return _frames()


def test_a_non_object_json_frame_is_reported_and_later_transcripts_still_arrive():
    frames = [
        json.dumps({"message_type": "session_started", "session_id": "s1"}),
        "null",
        json.dumps({"message_type": "committed_transcript", "text": "hello"}),
    ]
    conn = RealtimeConnection(FakeWebSocket(frames), 16000)
    errors, transcripts = [], []
    conn.on(RealtimeEvents.ERROR, lambda info: errors.append(info))
    conn.on(RealtimeEvents.COMMITTED_TRANSCRIPT, lambda info: transcripts.append(info))
    asyncio.run(conn._start_message_handler())
    assert [t["text"] for t in transcripts] == ["hello"]
    assert len(errors) == 1 and "Failed to parse message" in errors[0]["error"]


def test_every_non_object_json_shape_is_reported_the_same_way():
    for frame in ("null", "[]", '"text"', "42"):
        conn = RealtimeConnection(FakeWebSocket([frame]), 16000)
        errors = []
        conn.on(RealtimeEvents.ERROR, lambda info: errors.append(info))
        asyncio.run(conn._start_message_handler())
        assert len(errors) == 1, frame
        assert "Failed to parse message" in errors[0]["error"]
