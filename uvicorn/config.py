from __future__ import annotations
import asyncio
import inspect
import json
import logging
import logging.config
import os
import socket
import ssl
import sys
from collections.abc import Awaitable, Callable
from configparser import RawConfigParser
from pathlib import Path
from typing import IO, Any, Literal
import click
from uvicorn._compat import iscoroutinefunction
from uvicorn._types import ASGIApplication
from uvicorn.importer import ImportFromStringError, import_from_string
from uvicorn.logging import TRACE_LOG_LEVEL
from uvicorn.middleware.asgi2 import ASGI2Middleware
from uvicorn.middleware.message_logger import MessageLoggerMiddleware
from uvicorn.middleware.proxy_headers import ProxyHeadersMiddleware
from uvicorn.middleware.wsgi import WSGIMiddleware
HTTPProtocolType = Literal['auto', 'h11', 'httptools']
WSProtocolType = Literal['auto', 'none', 'websockets', 'websockets-sansio', 'wsproto']
LifespanType = Literal['auto', 'on', 'off']
LoopFactoryType = Literal['none', 'auto', 'asyncio', 'uvloop']
InterfaceType = Literal['auto', 'asgi3', 'asgi2', 'wsgi']
LOG_LEVELS: dict[str, int] = {'critical': logging.CRITICAL, 'error': logging.ERROR, 'warning': logging.WARNING, 'info': logging.INFO, 'debug': logging.DEBUG, 'trace': TRACE_LOG_LEVEL}
HTTP_PROTOCOLS: dict[str, str] = {'auto': 'uvicorn.protocols.http.auto:AutoHTTPProtocol', 'h11': 'uvicorn.protocols.http.h11_impl:H11Protocol', 'httptools': 'uvicorn.protocols.http.httptools_impl:HttpToolsProtocol'}
WS_PROTOCOLS: dict[str, str | None] = {'auto': 'uvicorn.protocols.websockets.auto:AutoWebSocketsProtocol', 'none': None, 'websockets': 'uvicorn.protocols.websockets.websockets_impl:WebSocketProtocol', 'websockets-sansio': 'uvicorn.protocols.websockets.websockets_sansio_impl:WebSocketsSansIOProtocol', 'wsproto': 'uvicorn.protocols.websockets.wsproto_impl:WSProtocol'}
LIFESPAN: dict[str, str] = {'auto': 'uvicorn.lifespan.on:LifespanOn', 'on': 'uvicorn.lifespan.on:LifespanOn', 'off': 'uvicorn.lifespan.off:LifespanOff'}
LOOP_FACTORIES: dict[str, str | None] = {'none': None, 'auto': 'uvicorn.loops.auto:auto_loop_factory', 'asyncio': 'uvicorn.loops.asyncio:asyncio_loop_factory', 'uvloop': 'uvicorn.loops.uvloop:uvloop_loop_factory'}
INTERFACES: list[InterfaceType] = ['auto', 'asgi3', 'asgi2', 'wsgi']
SSL_PROTOCOL_VERSION: int = ssl.PROTOCOL_TLS_SERVER
LOGGING_CONFIG: dict[str, Any] = {'version': 1, 'disable_existing_loggers': False, 'formatters': {'default': {'()': 'uvicorn.logging.DefaultFormatter', 'fmt': '%(levelprefix)s %(message)s', 'use_colors': None}, 'access': {'()': 'uvicorn.logging.AccessFormatter', 'fmt': '%(levelprefix)s %(client_addr)s - "%(request_line)s" %(status_code)s'}}, 'handlers': {'default': {'formatter': 'default', 'class': 'logging.StreamHandler', 'stream': 'ext://sys.stderr'}, 'access': {'formatter': 'access', 'class': 'logging.StreamHandler', 'stream': 'ext://sys.stdout'}}, 'loggers': {'uvicorn': {'handlers': ['default'], 'level': 'INFO', 'propagate': False}, 'uvicorn.error': {'level': 'INFO'}, 'uvicorn.access': {'handlers': ['access'], 'level': 'INFO', 'propagate': False}}}
logger = logging.getLogger('uvicorn.error')

def create_ssl_context(certfile: str | os.PathLike[str], keyfile: str | os.PathLike[str] | None, password: str | None, ssl_version: int, cert_reqs: int, ca_certs: str | os.PathLike[str] | None, ciphers: str | None) -> ssl.SSLContext:
    pass

def is_dir(path: Path) -> bool:
    pass

def resolve_reload_patterns(patterns_list: list[str], directories_list: list[str]) -> tuple[list[str], list[Path]]:
    pass

def _normalize_dirs(dirs: list[str] | str | None) -> list[str]:
    pass

class Config:

    def __init__(self, app: ASGIApplication | Callable[..., Any] | str, host: str='127.0.0.1', port: int=8000, uds: str | None=None, fd: int | None=None, loop: LoopFactoryType | str='auto', http: type[asyncio.Protocol] | HTTPProtocolType | str='auto', ws: type[asyncio.Protocol] | WSProtocolType | str='auto', ws_max_size: int=16 * 1024 * 1024, ws_max_queue: int=32, ws_ping_interval: float | None=20.0, ws_ping_timeout: float | None=20.0, ws_per_message_deflate: bool=True, lifespan: LifespanType='auto', env_file: str | os.PathLike[str] | None=None, log_config: dict[str, Any] | str | RawConfigParser | IO[Any] | None=LOGGING_CONFIG, log_level: str | int | None=None, access_log: bool=True, use_colors: bool | None=None, interface: InterfaceType='auto', reload: bool=False, reload_dirs: list[str] | str | None=None, reload_delay: float=0.25, reload_includes: list[str] | str | None=None, reload_excludes: list[str] | str | None=None, workers: int | None=None, proxy_headers: bool=True, server_header: bool=True, date_header: bool=True, forwarded_allow_ips: list[str] | str | None=None, root_path: str='', limit_concurrency: int | None=None, limit_max_requests: int | None=None, limit_max_requests_jitter: int=0, backlog: int=2048, timeout_keep_alive: int=5, timeout_notify: int=30, timeout_graceful_shutdown: int | None=None, timeout_worker_healthcheck: int=5, callback_notify: Callable[..., Awaitable[None]] | None=None, ssl_keyfile: str | os.PathLike[str] | None=None, ssl_certfile: str | os.PathLike[str] | None=None, ssl_keyfile_password: str | None=None, ssl_version: int=SSL_PROTOCOL_VERSION, ssl_cert_reqs: int=ssl.CERT_NONE, ssl_ca_certs: str | os.PathLike[str] | None=None, ssl_ciphers: str='TLSv1', headers: list[tuple[str, str]] | None=None, factory: bool=False, h11_max_incomplete_event_size: int | None=None):
        self.app = app
        self.host = host
        self.port = port
        self.uds = uds
        self.fd = fd
        self.loop = loop
        self.http = http
        self.ws = ws
        self.ws_max_size = ws_max_size
        self.ws_max_queue = ws_max_queue
        self.ws_ping_interval = ws_ping_interval
        self.ws_ping_timeout = ws_ping_timeout
        self.ws_per_message_deflate = ws_per_message_deflate
        self.lifespan = lifespan
        self.log_config = log_config
        self.log_level = log_level
        self.access_log = access_log
        self.use_colors = use_colors
        self.interface = interface
        self.reload = reload
        self.reload_delay = reload_delay
        self.workers = workers or 1
        self.proxy_headers = proxy_headers
        self.server_header = server_header
        self.date_header = date_header
        self.root_path = root_path
        self.limit_concurrency = limit_concurrency
        self.limit_max_requests = limit_max_requests
        self.limit_max_requests_jitter = limit_max_requests_jitter
        self.backlog = backlog
        self.timeout_keep_alive = timeout_keep_alive
        self.timeout_notify = timeout_notify
        self.timeout_graceful_shutdown = timeout_graceful_shutdown
        self.timeout_worker_healthcheck = timeout_worker_healthcheck
        self.callback_notify = callback_notify
        self.ssl_keyfile = ssl_keyfile
        self.ssl_certfile = ssl_certfile
        self.ssl_keyfile_password = ssl_keyfile_password
        self.ssl_version = ssl_version
        self.ssl_cert_reqs = ssl_cert_reqs
        self.ssl_ca_certs = ssl_ca_certs
        self.ssl_ciphers = ssl_ciphers
        self.headers: list[tuple[str, str]] = headers or []
        self.encoded_headers: list[tuple[bytes, bytes]] = []
        self.factory = factory
        self.h11_max_incomplete_event_size = h11_max_incomplete_event_size
        self.loaded = False
        self.configure_logging()
        self.reload_dirs: list[Path] = []
        self.reload_dirs_excludes: list[Path] = []
        self.reload_includes: list[str] = []
        self.reload_excludes: list[str] = []
        if (reload_dirs or reload_includes or reload_excludes) and (not self.should_reload):
            logger.warning('Current configuration will not reload as not all conditions are met, please refer to documentation.')
        if self.should_reload:
            reload_dirs = _normalize_dirs(reload_dirs)
            reload_includes = _normalize_dirs(reload_includes)
            reload_excludes = _normalize_dirs(reload_excludes)
            (self.reload_includes, self.reload_dirs) = resolve_reload_patterns(reload_includes, reload_dirs)
            (self.reload_excludes, self.reload_dirs_excludes) = resolve_reload_patterns(reload_excludes, [])
            reload_dirs_tmp = self.reload_dirs.copy()
            for directory in self.reload_dirs_excludes:
                for reload_directory in reload_dirs_tmp:
                    if directory == reload_directory or directory in reload_directory.parents:
                        try:
                            self.reload_dirs.remove(reload_directory)
                        except ValueError:
                            pass
            for pattern in self.reload_excludes:
                if pattern in self.reload_includes:
                    self.reload_includes.remove(pattern)
            if not self.reload_dirs:
                if reload_dirs:
                    logger.warning('Provided reload directories %s did not contain valid ' + 'directories, watching current working directory.', reload_dirs)
                self.reload_dirs = [Path.cwd()]
            logger.info('Will watch for changes in these directories: %s', sorted(list(map(str, self.reload_dirs))))
        if env_file is not None:
            from dotenv import load_dotenv
            logger.info("Loading environment from '%s'", env_file)
            load_dotenv(dotenv_path=env_file)
        if workers is None and 'WEB_CONCURRENCY' in os.environ:
            self.workers = int(os.environ['WEB_CONCURRENCY'])
        self.forwarded_allow_ips: list[str] | str
        if forwarded_allow_ips is None:
            self.forwarded_allow_ips = os.environ.get('FORWARDED_ALLOW_IPS', '127.0.0.1')
        else:
            self.forwarded_allow_ips = forwarded_allow_ips
        if self.reload and self.workers > 1:
            logger.warning('"workers" flag is ignored when reloading is enabled.')

    @property
    def asgi_version(self) -> Literal['2.0', '3.0']:
        pass

    @property
    def is_ssl(self) -> bool:
        pass

    @property
    def use_subprocess(self) -> bool:
        pass

    def configure_logging(self) -> None:
        pass

    def load(self) -> None:
        pass

    def setup_event_loop(self) -> None:
        pass

    def get_loop_factory(self) -> Callable[[], asyncio.AbstractEventLoop] | None:
        pass

    def bind_socket(self) -> socket.socket:
        pass

    @property
    def should_reload(self) -> bool:
        pass