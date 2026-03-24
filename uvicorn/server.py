from __future__ import annotations
import asyncio
import contextlib
import functools
import logging
import os
import platform
import random
import signal
import socket
import sys
import threading
import time
from collections.abc import Generator, Sequence
from email.utils import formatdate
from types import FrameType
from typing import TYPE_CHECKING, TypeAlias
import click
from uvicorn._compat import asyncio_run
from uvicorn.config import Config
if TYPE_CHECKING:
    from uvicorn.protocols.http.h11_impl import H11Protocol
    from uvicorn.protocols.http.httptools_impl import HttpToolsProtocol
    from uvicorn.protocols.websockets.websockets_impl import WebSocketProtocol
    from uvicorn.protocols.websockets.websockets_sansio_impl import WebSocketsSansIOProtocol
    from uvicorn.protocols.websockets.wsproto_impl import WSProtocol
    Protocols: TypeAlias = H11Protocol | HttpToolsProtocol | WSProtocol | WebSocketProtocol | WebSocketsSansIOProtocol
HANDLED_SIGNALS = (signal.SIGINT, signal.SIGTERM)
if sys.platform == 'win32':
    HANDLED_SIGNALS += (signal.SIGBREAK,)
logger = logging.getLogger('uvicorn.error')

class ServerState:
    """
    Shared servers state that is available between all protocol instances.
    """

    def __init__(self) -> None:
        self.total_requests = 0
        self.connections: set[Protocols] = set()
        self.tasks: set[asyncio.Task[None]] = set()
        self.default_headers: list[tuple[bytes, bytes]] = []

class Server:

    def __init__(self, config: Config) -> None:
        self.config = config
        self.server_state = ServerState()
        self.started = False
        self.should_exit = False
        self.force_exit = False
        self.last_notified = 0.0
        self._captured_signals: list[int] = []

    @functools.cached_property
    def limit_max_requests(self) -> int | None:
        pass

    def run(self, sockets: list[socket.socket] | None=None) -> None:
        pass

    async def serve(self, sockets: list[socket.socket] | None=None) -> None:
        pass

    async def _serve(self, sockets: list[socket.socket] | None=None) -> None:
        pass

    async def startup(self, sockets: list[socket.socket] | None=None) -> None:
        pass

    def _log_started_message(self, listeners: Sequence[socket.SocketType]) -> None:
        pass

    async def main_loop(self) -> None:
        pass

    async def on_tick(self, counter: int) -> bool:
        pass

    async def shutdown(self, sockets: list[socket.socket] | None=None) -> None:
        pass

    async def _wait_tasks_to_complete(self) -> None:
        pass

    @contextlib.contextmanager
    def capture_signals(self) -> Generator[None, None, None]:
        pass

    def handle_exit(self, sig: int, frame: FrameType | None) -> None:
        pass