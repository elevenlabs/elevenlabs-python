import errno
import io
import subprocess
import sys
from threading import Timer
from types import SimpleNamespace
from unittest.mock import Mock

import pytest

from elevenlabs import play as play_module


def _fake_ffplay(monkeypatch, exit_code, stderr=""):
    """Run a real subprocess in place of ffplay: it reads the audio from stdin,
    writes ``stderr`` and exits with ``exit_code``."""
    received = {}
    real_popen = subprocess.Popen

    def fake_popen(args, **kwargs):
        received["args"] = args
        script = (
            "import sys; data = sys.stdin.buffer.read(); "
            f"sys.stderr.write({stderr!r}); "
            f"sys.exit({exit_code})"
        )
        return real_popen([sys.executable, "-c", script], **kwargs)

    monkeypatch.setattr(play_module, "is_installed", lambda name: True)
    monkeypatch.setattr(play_module.subprocess, "Popen", fake_popen)
    return received


def test_play_returns_when_ffplay_succeeds(monkeypatch):
    received = _fake_ffplay(monkeypatch, exit_code=0)

    play_module.play(b"audio bytes")

    assert received["args"][0] == "ffplay"


def test_play_raises_when_ffplay_fails(monkeypatch):
    _fake_ffplay(monkeypatch, exit_code=1, stderr="error while loading shared libraries: libavdevice.so.61")

    with pytest.raises(ValueError, match="ffplay exited with status 1") as excinfo:
        play_module.play(b"audio bytes")

    assert "libavdevice.so.61" in str(excinfo.value)


def test_play_raises_without_error_output(monkeypatch):
    _fake_ffplay(monkeypatch, exit_code=2)

    with pytest.raises(ValueError, match=r"ffplay exited with status 2 and did not play the audio\.$"):
        play_module.play(b"audio bytes")


def test_play_joins_an_iterator_before_piping_it(monkeypatch):
    _fake_ffplay(monkeypatch, exit_code=0)

    play_module.play(iter([b"audio ", b"bytes"]))


def test_play_joins_a_list_of_chunks(monkeypatch):
    received = _fake_ffplay(monkeypatch, exit_code=0)

    play_module.play([b"audio ", b"bytes"])

    assert received["args"][0] == "ffplay"


def test_save_joins_a_list_of_chunks(tmp_path):
    target = tmp_path / "out.mp3"

    play_module.save([b"audio ", b"bytes"], str(target))

    assert target.read_bytes() == b"audio bytes"


def test_save_writes_bytes_unchanged(tmp_path):
    target = tmp_path / "out.mp3"

    play_module.save(b"audio bytes", str(target))

    assert target.read_bytes() == b"audio bytes"


def test_stream_returns_audio_when_mpv_succeeds(monkeypatch):
    received = _fake_ffplay(monkeypatch, exit_code=0)

    result = play_module.stream(iter([b"audio ", b"bytes"]))

    assert received["args"][0] == "mpv"
    assert result == b"audio bytes"


def test_stream_raises_when_mpv_fails(monkeypatch):
    _fake_ffplay(monkeypatch, exit_code=1, stderr="mpv: audio output init failed")

    with pytest.raises(ValueError, match="mpv exited with status 1") as excinfo:
        play_module.stream(iter([b"audio ", b"bytes"]))

    assert "audio output init failed" in str(excinfo.value)


def test_stream_raises_without_error_output(monkeypatch):
    _fake_ffplay(monkeypatch, exit_code=2)

    with pytest.raises(ValueError, match=r"mpv exited with status 2 and did not play the audio\.$"):
        play_module.stream(iter([b"audio"]))


def _fake_mpv_pipe_error(monkeypatch, platform, operation, error_number):
    stdin = Mock()
    getattr(stdin, operation).side_effect = OSError(error_number, "mpv stdin")
    proc = Mock(stdin=stdin, stderr=io.BytesIO(b"mpv: audio output init failed"), returncode=3)
    monkeypatch.setattr(play_module, "sys", SimpleNamespace(platform=platform), raising=False)
    monkeypatch.setattr(play_module, "is_installed", lambda name: True)
    monkeypatch.setattr(play_module.subprocess, "Popen", lambda *args, **kwargs: proc)
    return proc


@pytest.mark.parametrize("operation", ["write", "flush", "close"])
def test_stream_reports_mpv_failure_after_windows_closed_pipe(monkeypatch, operation):
    proc = _fake_mpv_pipe_error(monkeypatch, "win32", operation, errno.EINVAL)

    with pytest.raises(ValueError, match="mpv exited with status 3") as excinfo:
        play_module.stream(iter([b"audio"]))

    assert "audio output init failed" in str(excinfo.value)
    proc.stdin.close.assert_called_once_with()
    proc.wait.assert_called_once_with()


@pytest.mark.parametrize("platform, error_number", [("linux", errno.EINVAL), ("win32", errno.EIO)])
def test_stream_does_not_swallow_unexpected_pipe_errors(monkeypatch, platform, error_number):
    proc = _fake_mpv_pipe_error(monkeypatch, platform, "write", error_number)

    with pytest.raises(OSError) as excinfo:
        play_module.stream(iter([b"audio"]))

    assert excinfo.value.errno == error_number
    proc.kill.assert_called_once_with()
    proc.wait.assert_called_once_with()


def test_stream_drains_stderr_while_writing(monkeypatch):
    # The child deliberately fills its stderr pipe before reading any audio.
    # Without concurrent draining, both child and parent block on a pipe write.
    real_popen = subprocess.Popen
    processes = []
    watchdogs = []

    def fake_popen(args, **kwargs):
        script = (
            "import sys; sys.stderr.buffer.write(b'x' * (1024 * 1024) + b' important error'); "
            "sys.stderr.flush(); sys.stdin.buffer.read(); sys.exit(7)"
        )
        proc = real_popen([sys.executable, "-c", script], **kwargs)
        processes.append(proc)
        watchdog = Timer(5, proc.kill)
        watchdogs.append(watchdog)
        watchdog.start()
        return proc

    monkeypatch.setattr(play_module, "is_installed", lambda name: True)
    monkeypatch.setattr(play_module.subprocess, "Popen", fake_popen)
    try:
        with pytest.raises(ValueError, match="mpv exited with status 7") as excinfo:
            play_module.stream(iter([b"a" * (1024 * 1024)]))
        assert str(excinfo.value).endswith("important error")
        assert len(str(excinfo.value)) < 2200
    finally:
        for watchdog in watchdogs:
            watchdog.cancel()
            watchdog.join()
        for proc in processes:
            if proc.poll() is None:
                proc.kill()
                proc.wait()
