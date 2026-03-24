from __future__ import annotations
import logging
import os
import signal
import sys
import threading
from collections.abc import Callable, Iterator
from pathlib import Path
from socket import socket
from types import FrameType
import click
from uvicorn._subprocess import get_subprocess
from uvicorn.config import Config
HANDLED_SIGNALS = (signal.SIGINT, signal.SIGTERM)
logger = logging.getLogger('uvicorn.error')

class BaseReload:

    def __init__(self, config: Config, target: Callable[[list[socket] | None], None], sockets: list[socket]) -> None:
        self.config = config
        self.target = target
        self.sockets = sockets
        self.should_exit = threading.Event()
        self.pid = os.getpid()
        self.is_restarting = False
        self.reloader_name: str | None = None

    def signal_handler(self, sig: int, frame: FrameType | None) -> None:
        """
        A signal handler that is registered with the parent process.
        """
        pass

    def run(self) -> None:
        pass

    def pause(self) -> None:
        pass

    def __iter__(self) -> Iterator[list[Path] | None]:
        return self

    def __next__(self) -> list[Path] | None:
        return self.should_restart()

    def startup(self) -> None:
        pass

    def restart(self) -> None:
        pass

    def shutdown(self) -> None:
        pass

    def should_restart(self) -> list[Path] | None:
        pass

def _display_path(path: Path) -> str:
    pass