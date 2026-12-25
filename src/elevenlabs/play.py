import errno
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from typing import BinaryIO, Iterable, Iterator, Union


def is_installed(lib_name: str) -> bool:
    lib = shutil.which(lib_name)
    if lib is None:
        return False
    return True


def play(
    audio: Union[bytes, Iterable[bytes]], 
    notebook: bool = False, 
    use_ffmpeg: bool = True
) -> None:
    if not isinstance(audio, (bytes, bytearray)):
        audio = b"".join(audio)
    if notebook:
        try:
            from IPython.display import Audio, display  # type: ignore
        except ModuleNotFoundError:
            message = (
                "`pip install ipython` required when `notebook=True` "
            )
            raise ValueError(message)

        display(Audio(audio, rate=44100, autoplay=True))
    elif use_ffmpeg:
        if not is_installed("ffplay"):
            message = (
                "ffplay from ffmpeg not found, necessary to play audio. "
                "On mac you can install it with 'brew install ffmpeg'. "
                "On linux and windows you can install it from https://ffmpeg.org/"
            )
            raise ValueError(message)
        args = ["ffplay", "-autoexit", "-", "-nodisp"]
        proc = subprocess.Popen(
            args=args,
            stdout=subprocess.PIPE,
            stdin=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
        out, err = proc.communicate(input=audio)
        if proc.returncode != 0:
            # ffplay can be on PATH and still fail to play anything, e.g. a
            # build missing a shared library or an unusable audio device.
            # Without this check that failure was silent.
            detail = err.decode(errors="replace").strip()
            message = f"ffplay exited with status {proc.returncode} and did not play the audio."
            if detail:
                message += f" Its error output was:\n{detail[-2000:]}"
            raise ValueError(message)
    else:
        try:
            import io

            import sounddevice as sd  # type: ignore
            import soundfile as sf  # type: ignore
        except ModuleNotFoundError:
            message = (
                "`pip install sounddevice soundfile` required when `use_ffmpeg=False` "
            )
            raise ValueError(message)
        sd.play(*sf.read(io.BytesIO(audio)))
        sd.wait()


def save(audio: Union[bytes, Iterable[bytes]], filename: str) -> None:
    if not isinstance(audio, (bytes, bytearray)):
        audio = b"".join(audio)
    with open(filename, "wb") as f:
        f.write(audio)


def _is_closed_pipe(exc: OSError) -> bool:
    # On Windows a pipe whose reader has closed can surface as EINVAL.
    return isinstance(exc, BrokenPipeError) or (sys.platform == "win32" and exc.errno == errno.EINVAL)


def _read_stderr_tail(stderr: BinaryIO) -> bytes:
    # Drain continuously, retaining only enough bytes for 2000 UTF-8 characters.
    tail = b""
    with stderr:
        while True:
            chunk = stderr.read(8192)
            if not chunk:
                return tail
            tail = (tail + chunk)[-8192:]


def stream(audio_stream: Iterator[bytes]) -> bytes:
    if not is_installed("mpv"):
        message = (
            "mpv not found, necessary to stream audio. "
            "On mac you can install it with 'brew install mpv'. "
            "On linux and windows you can install it from https://mpv.io/"
        )
        raise ValueError(message)

    mpv_command = ["mpv", "--no-cache", "--no-terminal", "--", "fd://0"]
    mpv_process = subprocess.Popen(
        mpv_command,
        stdin=subprocess.PIPE,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.PIPE,
    )

    audio = b""

    # Drain stderr independently of input writes. Otherwise a full stderr pipe
    # can stop mpv reading stdin, leaving both processes blocked.
    with ThreadPoolExecutor(max_workers=1) as executor:
        stderr = executor.submit(_read_stderr_tail, mpv_process.stderr) if mpv_process.stderr else None
        try:
            try:
                for chunk in audio_stream:
                    if chunk is not None:
                        try:
                            mpv_process.stdin.write(chunk)  # type: ignore
                            mpv_process.stdin.flush()  # type: ignore
                        except OSError as exc:
                            if not _is_closed_pipe(exc):
                                raise
                            break
                        audio += chunk
            finally:
                if mpv_process.stdin:
                    try:
                        mpv_process.stdin.close()
                    except OSError as exc:
                        if not _is_closed_pipe(exc):
                            raise
            mpv_process.wait()
        except BaseException:
            # An input iterator or non-pipe I/O failure must not strand the
            # subprocess (or the stderr reader) waiting for each other.
            mpv_process.kill()
            mpv_process.wait()
            raise
        err = stderr.result() if stderr else b""
    if mpv_process.returncode != 0:
        detail = err.decode(errors="replace").strip()
        message = f"mpv exited with status {mpv_process.returncode} and did not play the audio."
        if detail:
            message += f" Its error output was:\n{detail[-2000:]}"
        raise ValueError(message)

    return audio
