import collections
import json
import random
import typing

RESUME_WINDOW_SECONDS = 600.0
MAX_RECONNECT_ATTEMPTS = 15
HANDSHAKE_TIMEOUT_SECONDS = 20.0
REPLAY_PIECE_BYTES = 8192
# With 8 KB pieces the diarizer falls behind a resend at REPLAY_SPEED and returns its
# commits without speakers; larger pieces keep it up.
DIARIZE_REPLAY_PIECE_SECONDS = 2.0
REPLAY_SPEED = 8.0
MIN_COMMIT_AUDIO_SECONDS = 0.3

# How long after its audio was sent a commit can still arrive (VAD silence, decoding,
# the server's checkpoint write). Audio sent earlier than this before the latest
# received commit lies before that commit's end, where no resume rewinds to.
COMMIT_LAG_SECONDS = 60.0
MAX_BUFFERED_SECONDS = RESUME_WINDOW_SECONDS + COMMIT_LAG_SECONDS
# A resumed socket that lasts this long counts as progress, like a new commit: the
# next drop gets a fresh attempt budget and window.
STABLE_SECONDS = 60.0

RESUMABLE_CLOSE_CODES = frozenset({1001, 1005, 1006, 1011, 1012, 1013, 1014})
TRANSIENT_REFUSALS = frozenset({"rate_limited", "resource_exhausted"})


def reconnect_delay(attempt: int) -> float:
    return min(10.0, 0.5 * 2 ** (attempt - 1)) * random.uniform(0.5, 1.0)


def audio_layout(audio_format: str, sample_rate: int) -> typing.Tuple[int, int]:
    """Sample rate and bytes per sample of the session timeline the server counts in."""
    kind, _, rate = audio_format.partition("_")
    return (int(rate) if rate.isdigit() else sample_rate), (1 if kind == "ulaw" else 2)


class _Audio:
    __slots__ = ("start", "data", "sent_at", "previous_text")

    def __init__(self, start: int, data: bytes, sent_at: float, previous_text: typing.Optional[str]):
        self.start = start
        self.data = data
        self.sent_at = sent_at
        self.previous_text = previous_text if start == 0 else None

    @property
    def end(self) -> int:
        return self.start + len(self.data)


class _Commit:
    __slots__ = ("position",)

    def __init__(self, position: int):
        self.position = position


COMMIT = object()
OVERFLOW = object()


class ReplayCursor:
    __slots__ = ("index", "offset", "previous_text")

    def __init__(self, index: int, offset: int):
        self.index = index
        self.offset = offset
        self.previous_text: typing.Optional[str] = None


class SentAudio:
    """
    The session's audio as sent, positioned in bytes on the session timeline, with
    each manual commit where it was made. Entries are addressed by a running index
    so a replay keeps its place while live audio is appended and old audio dropped.
    """

    def __init__(self, sample_rate: int, bytes_per_sample: int):
        self.sample_rate = sample_rate
        self.bytes_per_sample = bytes_per_sample
        self._entries: typing.Deque[typing.Union[_Audio, _Commit]] = collections.deque()
        self._dropped = 0
        self.end = 0
        self._first_previous_text: typing.Optional[str] = None

    @property
    def start(self) -> int:
        for entry in self._entries:
            if isinstance(entry, _Audio):
                return entry.start
        return self.end

    @property
    def previous_text_without_audio(self) -> typing.Optional[str]:
        return self._first_previous_text if self.end == 0 else None

    def reset(self) -> None:
        self._dropped += len(self._entries)
        self._entries.clear()
        self.end = 0
        self._first_previous_text = None

    def add_audio(self, data: bytes, now: float, previous_text: typing.Optional[str] = None) -> None:
        if not data:
            if self.end == 0 and previous_text is not None:
                self._first_previous_text = previous_text
            return
        if self.end == 0 and previous_text is None:
            previous_text = self._first_previous_text
        self._entries.append(_Audio(self.end, data, now, previous_text))
        self.end += len(data)
        limit = int(MAX_BUFFERED_SECONDS * self.sample_rate) * self.bytes_per_sample
        while self._entries and self.end - self.start > limit:
            self._pop()

    def add_commit(self) -> None:
        self._entries.append(_Commit(self.end))

    def restart_from(self, mark: int, now: float) -> None:
        """Starts a new timeline at 0 holding only what was added after `mark`."""
        self.forget_before(mark)
        kept = list(self._entries)
        self.reset()
        for entry in kept:
            if isinstance(entry, _Audio):
                offset = max(0, mark - entry.start)
                self.add_audio(entry.data[offset:], now, entry.previous_text if not offset else None)
            else:
                self.add_commit()

    def holds(self, position: int) -> bool:
        return self.start <= position <= self.end

    def forget_before(self, position: int) -> None:
        while self._entries:
            head = self._entries[0]
            if isinstance(head, _Commit):
                if head.position > position:
                    return
            elif head.end > position:
                return
            self._pop()

    def forget_sent_before(self, cutoff: float) -> None:
        while self._entries:
            head = self._entries[0]
            if isinstance(head, _Audio) and head.sent_at >= cutoff:
                return
            self._pop()

    def cursor_at(self, position: int) -> ReplayCursor:
        for i, entry in enumerate(self._entries):
            if isinstance(entry, _Commit):
                if entry.position > position:
                    return ReplayCursor(self._dropped + i, 0)
            elif entry.end > position:
                return ReplayCursor(self._dropped + i, max(0, position - entry.start))
        return ReplayCursor(self._dropped + len(self._entries), 0)

    def take(
        self, cursor: ReplayCursor, limit: int, now: float
    ) -> typing.Union[bytes, object, None]:
        """
        The next piece to resend from the cursor: audio, COMMIT, None once caught up, or
        OVERFLOW when the size limit dropped audio the replay had not resent yet.
        """
        if cursor.index < self._dropped:
            return OVERFLOW
        k = cursor.index - self._dropped
        if k >= len(self._entries):
            return None
        first = self._entries[k]
        if isinstance(first, _Commit):
            cursor.index, cursor.offset = cursor.index + 1, 0
            return COMMIT
        cursor.previous_text = first.previous_text if cursor.offset == 0 else None
        piece = bytearray()
        while k < len(self._entries) and len(piece) < limit:
            entry = self._entries[k]
            if not isinstance(entry, _Audio):
                break
            entry.sent_at = now
            rest = entry.data[cursor.offset:]
            room = limit - len(piece)
            if len(rest) > room:
                room -= room % self.bytes_per_sample
                piece += rest[:room]
                cursor.offset += room
                break
            piece += rest
            k += 1
            cursor.index, cursor.offset = cursor.index + 1, 0
        return bytes(piece)

    def _pop(self) -> None:
        self._entries.popleft()
        self._dropped += 1


class SessionResume:
    """What a connection keeps to resume its session after the socket drops."""

    def __init__(
        self,
        connect: typing.Callable[[typing.Dict[str, str]], typing.Awaitable[typing.Any]],
        sample_rate: int,
        bytes_per_sample: int,
        diarize: bool = False,
    ):
        self._connect = connect
        # A commit's diarized_transcript follows it by a few seconds, so with diarize the
        # session resumes after the last one received and keeps its commit's audio until then.
        self.diarize = diarize
        self.audio = SentAudio(sample_rate, bytes_per_sample)
        self.enabled = True
        self.live = True
        self.session_id: typing.Optional[str] = None
        self.token: typing.Optional[str] = None
        self.last_segment_index = -1
        self.last_diarized_index = -1
        self._undiarized_commits: typing.Dict[int, float] = {}
        self._delivered: typing.Dict[typing.Tuple[int, str], None] = {}
        self._delivered_details: typing.Deque[str] = collections.deque(maxlen=256)
        self._repeated_commits: typing.Deque[typing.Tuple[str, typing.Set[str]]] = collections.deque(maxlen=32)
        self.uncommitted_bytes = 0
        self.awaiting_first_commit = False
        self.drop_position = 0
        self.outage_start = 0
        self.streak_started: typing.Optional[float] = None
        self.attempts = 0
        self.resumed_at: typing.Optional[float] = None
        self._stop_when_live = False

    @property
    def resumable(self) -> bool:
        return self.enabled and bool(self.session_id and self.token)

    def started(self, message: typing.Dict[str, typing.Any]) -> None:
        token = message.get("resume_token")
        if not token:
            if self.live:
                self.stop()
            else:
                self._stop_when_live = True
            return
        self.session_id = message.get("session_id")
        self.token = token

    def new_session(self, now: float) -> None:
        """Keeps only the audio sent since the drop, to resend to the new session."""
        self.session_id = None
        self.token = None
        self.last_segment_index = -1
        self.last_diarized_index = -1
        self._undiarized_commits.clear()
        self._delivered.clear()
        self._delivered_details.clear()
        self._repeated_commits.clear()
        # With diarize a replay resends commits already delivered, which a new session must not get again.
        start = max(self.drop_position, self.outage_start) if self.diarize else self.drop_position
        self.audio.restart_from(start, now)
        self.drop_position = 0
        self.outage_start = 0

    def go_live(self) -> None:
        self.live = True
        if self._stop_when_live:
            self.stop()

    def stop(self) -> None:
        self.enabled = False
        self.live = True
        self._stop_when_live = False
        self.audio.reset()

    def progressed(self) -> None:
        self.streak_started = None
        self.attempts = 0

    def is_new_commit(self, message: typing.Dict[str, typing.Any], sent_again: bool = True) -> bool:
        index = message.get("segment_index")
        text = message.get("text")
        if isinstance(index, int) and index <= self.last_segment_index:
            if sent_again and isinstance(text, str):
                self._repeated_commits.append((text, set()))
            return False
        if isinstance(index, int):
            self.last_segment_index = index
        return True

    def commit_received(self, index: typing.Any, now: float) -> typing.Optional[float]:
        """When the new commit arrived, once the audio it covers can be forgotten."""
        if not self.diarize or not isinstance(index, int):
            return now
        self._undiarized_commits[index] = now
        if len(self._undiarized_commits) > 256:
            del self._undiarized_commits[next(iter(self._undiarized_commits))]
        return None

    def diarized_received(self, index: typing.Any) -> typing.Optional[float]:
        """When its commit arrived, if the audio that commit covers can now be forgotten."""
        if not isinstance(index, int) or index <= self.last_diarized_index:
            return None
        self.last_diarized_index = index
        committed_at = self._undiarized_commits.get(index)
        for waiting in [i for i in self._undiarized_commits if i <= index]:
            del self._undiarized_commits[waiting]
        return committed_at

    def first_delivery(self, index: typing.Optional[int], message_type: str) -> bool:
        if not isinstance(index, int):
            return True
        key = (index, message_type)
        if key in self._delivered:
            return False
        self._delivered[key] = None
        if len(self._delivered) > 256:
            del self._delivered[next(iter(self._delivered))]
        return True

    def should_deliver_detail(self, message: typing.Dict[str, typing.Any]) -> bool:
        # Follow-ups carry no segment index and can arrive after later commits. The first
        # follow-up of each type after commits the server sent again settles that type for all
        # of them: dropped if it is an exact copy of one already delivered for one of them,
        # delivered otherwise. A repeat can then slip through, but none can drop a later
        # follow-up.
        message_type, text = message.get("message_type"), message.get("text")
        key = json.dumps(message, sort_keys=True, default=str)
        pending = [(commit_text, settled) for commit_text, settled in self._repeated_commits if message_type not in settled]
        for _, settled in pending:
            settled.add(typing.cast(str, message_type))
        if key in self._delivered_details and any(commit_text == text for commit_text, _ in pending):
            return False
        self._delivered_details.append(key)
        return True

    def has_enough_audio_to_commit(self) -> bool:
        bytes_per_second = self.audio.sample_rate * self.audio.bytes_per_sample
        return self.uncommitted_bytes >= MIN_COMMIT_AUDIO_SECONDS * bytes_per_second

    def position(self, seconds: float) -> int:
        return int(round(seconds * self.audio.sample_rate)) * self.audio.bytes_per_sample

    def connect(self) -> typing.Awaitable[typing.Any]:
        """Asks to resume the session, or opens a new one once the session is gone."""
        if not self.resumable:
            return self._connect({})
        return self._connect(
            {
                "xi-session-id": typing.cast(str, self.session_id),
                "xi-resume-token": typing.cast(str, self.token),
                "xi-resume-last-segment-index": str(
                    self.last_diarized_index if self.diarize else self.last_segment_index
                ),
            }
        )
