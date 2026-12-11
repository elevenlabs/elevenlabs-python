"""Loopback helpers for Speech Engine server tests."""

import asyncio
import json
import typing

import pytest
from .test_speech_engine_auth import _run_server_briefly, _server_port
from websockets.asyncio.client import connect as ws_connect
from websockets.exceptions import InvalidStatus

from elevenlabs.speech_engine import SpeechEngineServer


async def connect_and_init(server: SpeechEngineServer, headers: typing.Dict[str, str]) -> typing.Dict[str, typing.Any]:
    """Connect, send init, return the first message (init_ack); raises InvalidStatus on rejection."""
    async with ws_connect(f"ws://127.0.0.1:{_server_port(server)}", additional_headers=headers) as ws:
        await ws.send(json.dumps({"type": "init", "conversation_id": "conv_1"}))
        return json.loads(await asyncio.wait_for(ws.recv(), timeout=2))


async def expect_401(server: SpeechEngineServer, headers: typing.Any) -> None:
    with pytest.raises(InvalidStatus) as exc:
        async with ws_connect(f"ws://127.0.0.1:{_server_port(server)}", additional_headers=headers):
            pass
    assert exc.value.response.status_code == 401


class Running:
    def __init__(self, server: SpeechEngineServer) -> None:
        self.server = server
        self.task = None  # type: typing.Any

    async def __aenter__(self) -> SpeechEngineServer:
        self.task = await _run_server_briefly(self.server)
        if self.task.done():
            self.task.result()
        return self.server

    async def __aexit__(self, *exc: typing.Any) -> None:
        await self.server.stop()
        await self.task
