from __future__ import annotations
import asyncio
import contextvars
import http
import logging
import re
import urllib
from asyncio.events import TimerHandle
from collections import deque
from collections.abc import Callable
from typing import Any, Literal, cast
import httptools
from uvicorn._types import ASGI3Application, ASGIReceiveEvent, ASGISendEvent, HTTPRequestEvent, HTTPResponseStartEvent, HTTPScope
from uvicorn.config import Config
from uvicorn.logging import TRACE_LOG_LEVEL
from uvicorn.protocols.http.flow_control import CLOSE_HEADER, HIGH_WATER_LIMIT, FlowControl, service_unavailable
from uvicorn.protocols.utils import get_client_addr, get_local_addr, get_path_with_query_string, get_remote_addr, is_ssl
from uvicorn.server import ServerState
HEADER_RE = re.compile(b'[\x00-\x1f\x7f()<>@,;:\\[\\]={} \t\\\\"]')
HEADER_VALUE_RE = re.compile(b'[\x00-\x08\n-\x1f\x7f]')

def _get_status_line(status_code: int) -> bytes:
    pass
STATUS_LINE = {status_code: _get_status_line(status_code) for status_code in range(100, 600)}

class HttpToolsProtocol(asyncio.Protocol):

    def __init__(self, config: Config, server_state: ServerState, app_state: dict[str, Any], _loop: asyncio.AbstractEventLoop | None=None) -> None:
        if not config.loaded:
            config.load()
        self.config = config
        self.app = config.loaded_app
        self.loop = _loop or asyncio.get_event_loop()
        self.logger = logging.getLogger('uvicorn.error')
        self.access_logger = logging.getLogger('uvicorn.access')
        self.access_log = self.access_logger.hasHandlers()
        self.parser = httptools.HttpRequestParser(self)
        try:
            self.parser.set_dangerous_leniencies(lenient_data_after_close=True)
        except AttributeError:
            pass
        self.ws_protocol_class = config.ws_protocol_class
        self.root_path = config.root_path
        self.limit_concurrency = config.limit_concurrency
        self.app_state = app_state
        self.timeout_keep_alive_task: TimerHandle | None = None
        self.timeout_keep_alive = config.timeout_keep_alive
        self.server_state = server_state
        self.connections = server_state.connections
        self.tasks = server_state.tasks
        self.transport: asyncio.Transport = None
        self.flow: FlowControl = None
        self.server: tuple[str, int | None] | None = None
        self.client: tuple[str, int] | None = None
        self.scheme: Literal['http', 'https'] | None = None
        self.pipeline: deque[tuple[RequestResponseCycle, ASGI3Application]] = deque()
        self.scope: HTTPScope = None
        self.headers: list[tuple[bytes, bytes]] = None
        self.expect_100_continue = False
        self.cycle: RequestResponseCycle = None

    def connection_made(self, transport: asyncio.Transport) -> None:
        pass

    def connection_lost(self, exc: Exception | None) -> None:
        pass

    def eof_received(self) -> None:
        pass

    def _unset_keepalive_if_required(self) -> None:
        pass

    def _get_upgrade(self) -> bytes | None:
        pass

    def _should_upgrade_to_ws(self) -> bool:
        pass

    def _unsupported_upgrade_warning(self) -> None:
        pass

    def _should_upgrade(self) -> bool:
        pass

    def data_received(self, data: bytes) -> None:
        pass

    def handle_websocket_upgrade(self) -> None:
        pass

    def send_400_response(self, msg: str) -> None:
        pass

    def on_message_begin(self) -> None:
        pass

    def on_url(self, url: bytes) -> None:
        pass

    def on_header(self, name: bytes, value: bytes) -> None:
        pass

    def on_headers_complete(self) -> None:
        pass

    def on_body(self, body: bytes) -> None:
        pass

    def on_message_complete(self) -> None:
        pass

    def on_response_complete(self) -> None:
        pass

    def shutdown(self) -> None:
        """
        Called by the server to commence a graceful shutdown.
        """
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

    def timeout_keep_alive_handler(self) -> None:
        """
        Called on a keep-alive connection if no new data is received after a short
        delay.
        """
        pass

class RequestResponseCycle:

    def __init__(self, scope: HTTPScope, transport: asyncio.Transport, flow: FlowControl, logger: logging.Logger, access_logger: logging.Logger, access_log: bool, default_headers: list[tuple[bytes, bytes]], message_event: asyncio.Event, expect_100_continue: bool, keep_alive: bool, on_response: Callable[..., None]):
        self.scope = scope
        self.transport = transport
        self.flow = flow
        self.logger = logger
        self.access_logger = access_logger
        self.access_log = access_log
        self.default_headers = default_headers
        self.message_event = message_event
        self.on_response = on_response
        self.disconnected = False
        self.keep_alive = keep_alive
        self.waiting_for_100_continue = expect_100_continue
        self.body = bytearray()
        self.more_body = True
        self.response_started = False
        self.response_complete = False
        self.chunked_encoding: bool | None = None
        self.expected_content_length = 0

    async def run_asgi(self, app: ASGI3Application) -> None:
        pass

    async def send_500_response(self) -> None:
        pass

    async def send(self, message: ASGISendEvent) -> None:
        pass

    async def receive(self) -> ASGIReceiveEvent:
        pass