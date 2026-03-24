from __future__ import annotations
import asyncio
import logging
from typing import Any, Literal, cast
from urllib.parse import unquote
import wsproto
from wsproto import ConnectionType, events
from wsproto.connection import ConnectionState
from wsproto.extensions import Extension, PerMessageDeflate
from wsproto.utilities import LocalProtocolError, RemoteProtocolError
from uvicorn._types import ASGI3Application, ASGISendEvent, WebSocketAcceptEvent, WebSocketCloseEvent, WebSocketEvent, WebSocketResponseBodyEvent, WebSocketResponseStartEvent, WebSocketScope, WebSocketSendEvent
from uvicorn.config import Config
from uvicorn.logging import TRACE_LOG_LEVEL
from uvicorn.protocols.utils import ClientDisconnected, get_client_addr, get_local_addr, get_path_with_query_string, get_remote_addr, is_ssl
from uvicorn.server import ServerState

class WSProtocol(asyncio.Protocol):

    def __init__(self, config: Config, server_state: ServerState, app_state: dict[str, Any], _loop: asyncio.AbstractEventLoop | None=None) -> None:
        if not config.loaded:
            config.load()
        self.config = config
        self.app = cast(ASGI3Application, config.loaded_app)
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
        self.queue: asyncio.Queue[WebSocketEvent] = asyncio.Queue()
        self.handshake_complete = False
        self.close_sent = False
        self.response_started = False
        self.conn = wsproto.WSConnection(connection_type=ConnectionType.SERVER)
        self.read_paused = False
        self.writable = asyncio.Event()
        self.writable.set()
        self.bytes = b''
        self.text = ''

    def connection_made(self, transport: asyncio.Transport) -> None:
        pass

    def connection_lost(self, exc: Exception | None) -> None:
        pass

    def eof_received(self) -> None:
        pass

    def data_received(self, data: bytes) -> None:
        pass

    def handle_events(self) -> None:
        pass

    def pause_writing(self) -> None:
        """
        Called by the transport when the write buffer exceeds the high water mark.
        """
        pass

    def resume_writing(self) -> None:
        """
        Called by the transport when the write buffer drops below the low water mark.
        """
        pass

    def shutdown(self) -> None:
        pass

    def on_task_complete(self, task: asyncio.Task[None]) -> None:
        pass

    def handle_connect(self, event: events.Request) -> None:
        pass

    def handle_text(self, event: events.TextMessage) -> None:
        pass

    def handle_bytes(self, event: events.BytesMessage) -> None:
        pass

    def handle_close(self, event: events.CloseConnection) -> None:
        pass

    def handle_ping(self, event: events.Ping) -> None:
        pass

    def send_500_response(self) -> None:
        pass

    async def run_asgi(self) -> None:
        pass

    async def send(self, message: ASGISendEvent) -> None:
        pass

    async def receive(self) -> WebSocketEvent:
        pass