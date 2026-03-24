from __future__ import annotations
import asyncio
import socket
import urllib.parse
from uvicorn._types import WWWScope

class ClientDisconnected(OSError):
    ...

def get_remote_addr(transport: asyncio.Transport) -> tuple[str, int] | None:
    pass

def get_local_addr(transport: asyncio.Transport) -> tuple[str, int | None] | None:
    pass

def is_ssl(transport: asyncio.Transport) -> bool:
    pass

def get_client_addr(scope: WWWScope) -> str:
    pass

def get_path_with_query_string(scope: WWWScope) -> str:
    pass