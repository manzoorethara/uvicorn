from __future__ import annotations
import logging
from collections.abc import Callable, Iterator
from pathlib import Path
from socket import socket
from uvicorn.config import Config
from uvicorn.supervisors.basereload import BaseReload
logger = logging.getLogger('uvicorn.error')

class StatReload(BaseReload):

    def __init__(self, config: Config, target: Callable[[list[socket] | None], None], sockets: list[socket]) -> None:
        super().__init__(config, target, sockets)
        self.reloader_name = 'StatReload'
        self.mtimes: dict[Path, float] = {}
        if config.reload_excludes or config.reload_includes:
            logger.warning('--reload-include and --reload-exclude have no effect unless watchfiles is installed.')

    def should_restart(self) -> list[Path] | None:
        pass

    def restart(self) -> None:
        pass

    def iter_py_files(self) -> Iterator[Path]:
        pass