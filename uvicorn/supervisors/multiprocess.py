from __future__ import annotations
import logging
import os
import signal
import threading
from collections.abc import Callable
from multiprocessing import Pipe
from socket import socket
from typing import Any
import click
from uvicorn._subprocess import get_subprocess
from uvicorn.config import Config
SIGNALS = {getattr(signal, f'SIG{x}'): x for x in 'INT TERM BREAK HUP QUIT TTIN TTOU USR1 USR2 WINCH'.split() if hasattr(signal, f'SIG{x}')}
logger = logging.getLogger('uvicorn.error')

class Process:

    def __init__(self, config: Config, target: Callable[[list[socket] | None], None], sockets: list[socket]) -> None:
        self.real_target = target
        (self.parent_conn, self.child_conn) = Pipe()
        self.process = get_subprocess(config, self.target, sockets)

    def ping(self, timeout: float=5) -> bool:
        pass

    def pong(self) -> None:
        pass

    def always_pong(self) -> None:
        pass

    def target(self, sockets: list[socket] | None=None) -> Any:
        pass

    def is_alive(self, timeout: float=5) -> bool:
        pass

    def start(self) -> None:
        pass

    def terminate(self) -> None:
        pass

    def kill(self) -> None:
        pass

    def join(self) -> None:
        pass

    @property
    def pid(self) -> int | None:
        pass

class Multiprocess:

    def __init__(self, config: Config, target: Callable[[list[socket] | None], None], sockets: list[socket]) -> None:
        self.config = config
        self.target = target
        self.sockets = sockets
        self.processes_num = config.workers
        self.processes: list[Process] = []
        self.should_exit = threading.Event()
        self.signal_queue: list[int] = []
        for sig in SIGNALS:
            signal.signal(sig, lambda sig, frame: self.signal_queue.append(sig))

    def init_processes(self) -> None:
        pass

    def terminate_all(self) -> None:
        pass

    def join_all(self) -> None:
        pass

    def restart_all(self) -> None:
        pass

    def run(self) -> None:
        pass

    def keep_subprocess_alive(self) -> None:
        pass

    def handle_signals(self) -> None:
        pass

    def handle_int(self) -> None:
        pass

    def handle_term(self) -> None:
        pass

    def handle_break(self) -> None:
        pass

    def handle_hup(self) -> None:
        pass

    def handle_ttin(self) -> None:
        pass

    def handle_ttou(self) -> None:
        pass