from __future__ import annotations
import asyncio
import logging
import sys
from asyncio.transports import BaseTransport, Transport
from http import HTTPStatus
from typing import Any, Literal, cast
from urllib.parse import unquote
from websockets.exceptions import InvalidState
from websockets.extensions.permessage_deflate import ServerPerMessageDeflateFactory
from websockets.frames import Frame, Opcode
from websockets.http11 import Request
from websockets.server import ServerProtocol
from uvicorn._types import ASGIReceiveEvent, ASGISendEvent, WebSocketAcceptEvent, WebSocketCloseEvent, WebSocketResponseBodyEvent, WebSocketResponseStartEvent, WebSocketScope, WebSocketSendEvent
from uvicorn.config import Config
from uvicorn.logging import TRACE_LOG_LEVEL
from uvicorn.protocols.utils import ClientDisconnected, get_client_addr, get_local_addr, get_path_with_query_string, get_remote_addr, is_ssl
from uvicorn.server import ServerState
if sys.version_info >= (3, 11):
    from typing import assert_never
else:
    from typing_extensions import assert_never

class WebSocketsSansIOProtocol(asyncio.Protocol):

    def __init__(self, config: Config, server_state: ServerState, app_state: dict[str, Any], _loop: asyncio.AbstractEventLoop | None=None) -> None:
        if not config.loaded:
            config.load()
        self.config = config
        self.app = config.loaded_app
        self.loop = _loop or asyncio.get_event_loop()
        self.logger = logging.getLogger('uvicorn.error')
        self.root_path = config.root_path
        self.app_state = app_state
        self.connections = server_state.connections
        self.tasks = server_state.tasks
        self.default_headers = server_state.default_headers
        self.transport: asyncio.Transport = None
        self.server: tuple[str, int | None] | None = None
        self.client: tuple[str, int] | None = None
        self.scheme: Literal['wss', 'ws'] = None
        self.queue: asyncio.Queue[ASGIReceiveEvent] = asyncio.Queue()
        self.handshake_initiated = False
        self.handshake_complete = False
        self.close_sent = False
        self.initial_response: tuple[int, list[tuple[str, str]], bytes] | None = None
        extensions = []
        if self.config.ws_per_message_deflate:
            extensions = [ServerPerMessageDeflateFactory(server_max_window_bits=12, client_max_window_bits=12, compress_settings={'memLevel': 5})]
        self.conn = ServerProtocol(extensions=extensions, max_size=self.config.ws_max_size, logger=logging.getLogger('uvicorn.error'))
        self.read_paused = False
        self.writable = asyncio.Event()
        self.writable.set()
        self.bytes = b''

    def connection_made(self, transport: BaseTransport) -> None:
        """Called when a connection is made."""
        pass

    def connection_lost(self, exc: Exception | None) -> None:
        pass

    def eof_received(self) -> None:
        pass

    def shutdown(self) -> None:
        pass

    def data_received(self, data: bytes) -> None:
        pass

    def handle_events(self) -> None:
        pass

    def handle_connect(self, event: Request) -> None:
        pass

    def handle_cont(self, event: Frame) -> None:
        pass

    def handle_text(self, event: Frame) -> None:
        pass

    def handle_bytes(self, event: Frame) -> None:
        pass

    def send_receive_event_to_app(self) -> None:
        pass

    def handle_ping(self) -> None:
        pass

    def handle_close(self, event: Frame) -> None:
        pass

    def handle_parser_exception(self) -> None:
        pass

    def on_task_complete(self, task: asyncio.Task[None]) -> None:
        pass

    async def run_asgi(self) -> None:
        pass

    def send_500_response(self) -> None:
        pass

    async def send(self, message: ASGISendEvent) -> None:
        pass

    async def receive(self) -> ASGIReceiveEvent:
        pass