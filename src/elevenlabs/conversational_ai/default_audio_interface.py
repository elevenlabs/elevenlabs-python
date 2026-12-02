from typing import Callable, Awaitable, Optional
import queue
import threading
import asyncio

from .conversation import AudioInterface, AsyncAudioInterface


_SAMPLE_RATE = 16000


def _resolve_input_frames_per_buffer(
    default_frames: int, input_chunk_duration_ms: Optional[int]
) -> int:
    if input_chunk_duration_ms is None:
        return default_frames
    if isinstance(input_chunk_duration_ms, bool) or input_chunk_duration_ms <= 0:
        raise ValueError("input_chunk_duration_ms must be a positive number")
    frames = int(round(_SAMPLE_RATE * input_chunk_duration_ms / 1000))
    if frames <= 0:
        raise ValueError("input_chunk_duration_ms is too small for 16kHz audio")
    return frames


class DefaultAudioInterface(AudioInterface):
    INPUT_FRAMES_PER_BUFFER = 4000  # 250ms @ 16kHz
    OUTPUT_FRAMES_PER_BUFFER = 1000  # 62.5ms @ 16kHz

    def __init__(self, input_chunk_duration_ms: Optional[int] = None):
        self.input_frames_per_buffer = _resolve_input_frames_per_buffer(
            self.INPUT_FRAMES_PER_BUFFER, input_chunk_duration_ms
        )
        try:
            import pyaudio
        except ImportError:
            raise ImportError("To use DefaultAudioInterface you must install pyaudio.")
        self.pyaudio = pyaudio
        self._running = False
        self._lock = threading.Lock()

    def start(self, input_callback: Callable[[bytes], None]):
        with self._lock:
            self._stop()
            self._start(input_callback)

    def stop(self):
        with self._lock:
            self._stop()

    def _start(self, input_callback: Callable[[bytes], None]):
        self.input_callback = input_callback

        # Audio output is buffered so we can handle interruptions.
        # Start a separate thread to handle writing to the output stream.
        self.output_queue: queue.Queue[bytes] = queue.Queue()
        self.should_stop = threading.Event()
        self.output_thread = threading.Thread(target=self._output_thread)
        should_stop = self.should_stop

        def in_callback(in_data, frame_count, time_info, status):
            if not should_stop.is_set():
                input_callback(in_data)
            return (None, self.pyaudio.paContinue)

        self.p = self.pyaudio.PyAudio()
        self.in_stream = self.p.open(
            format=self.pyaudio.paInt16,
            channels=1,
            rate=16000,
            input=True,
            stream_callback=in_callback,
            frames_per_buffer=self.input_frames_per_buffer,
            start=True,
        )
        self.out_stream = self.p.open(
            format=self.pyaudio.paInt16,
            channels=1,
            rate=16000,
            output=True,
            frames_per_buffer=self.OUTPUT_FRAMES_PER_BUFFER,
            start=True,
        )

        self.output_thread.start()
        self._running = True

    def _stop(self):
        if not self._running:
            return
        self._running = False
        self.should_stop.set()
        self.output_thread.join()
        self.in_stream.stop_stream()
        self.in_stream.close()
        self.out_stream.close()
        self.p.terminate()

    def output(self, audio: bytes):
        self.output_queue.put(audio)

    def interrupt(self):
        # Clear the output queue to stop any audio that is currently playing.
        # Note: We can't atomically clear the whole queue, but we are doing
        # it from the message handling thread so no new audio will be added
        # while we are clearing.
        try:
            while True:
                _ = self.output_queue.get(block=False)
        except queue.Empty:
            pass

    def _output_thread(self):
        while not self.should_stop.is_set():
            try:
                audio = self.output_queue.get(timeout=0.25)
                self.out_stream.write(audio)
            except queue.Empty:
                pass


class AsyncDefaultAudioInterface(AsyncAudioInterface):
    INPUT_FRAMES_PER_BUFFER = 4000  # 250ms @ 16kHz
    OUTPUT_FRAMES_PER_BUFFER = 1000  # 62.5ms @ 16kHz

    def __init__(self, input_chunk_duration_ms: Optional[int] = None):
        self.input_frames_per_buffer = _resolve_input_frames_per_buffer(
            self.INPUT_FRAMES_PER_BUFFER, input_chunk_duration_ms
        )
        try:
            import pyaudio
        except ImportError:
            raise ImportError("To use AsyncDefaultAudioInterface you must install pyaudio.")
        self.pyaudio = pyaudio
        self._running = False

    async def start(self, input_callback: Callable[[bytes], Awaitable[None]]):
        if self._running:
            await self.stop()
        self.input_callback = input_callback

        # Audio output is buffered so we can handle interruptions.
        # Start a separate task to handle writing to the output stream.
        self.output_queue: asyncio.Queue[bytes] = asyncio.Queue()
        self.should_stop = asyncio.Event()
        should_stop = self.should_stop
        loop = asyncio.get_running_loop()

        def in_callback(in_data, frame_count, time_info, status):
            if not should_stop.is_set():
                coroutine = input_callback(in_data)
                try:
                    asyncio.run_coroutine_threadsafe(coroutine, loop)
                except RuntimeError:
                    coroutine.close()
                    if not loop.is_closed():
                        raise
            return (None, self.pyaudio.paContinue)

        self.p = self.pyaudio.PyAudio()
        self.in_stream = self.p.open(
            format=self.pyaudio.paInt16,
            channels=1,
            rate=16000,
            input=True,
            stream_callback=in_callback,
            frames_per_buffer=self.input_frames_per_buffer,
            start=True,
        )
        self.out_stream = self.p.open(
            format=self.pyaudio.paInt16,
            channels=1,
            rate=16000,
            output=True,
            frames_per_buffer=self.OUTPUT_FRAMES_PER_BUFFER,
            start=True,
        )

        # Start the output task
        self.output_task = asyncio.create_task(self._output_task(should_stop, self.output_queue, self.out_stream))
        self._running = True

    async def stop(self):
        if not self._running:
            return
        self._running = False
        should_stop, output_task, in_stream, out_stream, p = (
            self.should_stop,
            self.output_task,
            self.in_stream,
            self.out_stream,
            self.p,
        )
        should_stop.set()
        await output_task
        in_stream.stop_stream()
        in_stream.close()
        out_stream.close()
        p.terminate()

    async def output(self, audio: bytes):
        await self.output_queue.put(audio)

    async def interrupt(self):
        # Clear the output queue to stop any audio that is currently playing.
        try:
            while True:
                try:
                    _ = self.output_queue.get_nowait()
                except asyncio.QueueEmpty:
                    break
        except AttributeError:
            # In Python 3.8, it's asyncio.QueueEmpty, in 3.10+ it's asyncio.QueueEmpty
            while not self.output_queue.empty():
                try:
                    _ = self.output_queue.get_nowait()
                except:
                    break

    async def _output_task(self, should_stop: asyncio.Event, output_queue: "asyncio.Queue[bytes]", out_stream):
        while not should_stop.is_set():
            try:
                audio = await asyncio.wait_for(output_queue.get(), timeout=0.25)
                out_stream.write(audio)
            except asyncio.TimeoutError:
                pass
