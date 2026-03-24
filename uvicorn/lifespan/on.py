from __future__ import annotations
import asyncio
import logging
from asyncio import Queue
from typing import Any
from uvicorn import Config
from uvicorn._types import LifespanScope, LifespanShutdownCompleteEvent, LifespanShutdownEvent, LifespanShutdownFailedEvent, LifespanStartupCompleteEvent, LifespanStartupEvent, LifespanStartupFailedEvent
LifespanReceiveMessage = LifespanStartupEvent | LifespanShutdownEvent
LifespanSendMessage = LifespanStartupFailedEvent | LifespanShutdownFailedEvent | LifespanStartupCompleteEvent | LifespanShutdownCompleteEvent
STATE_TRANSITION_ERROR = 'Got invalid state transition on lifespan protocol.'

class LifespanOn:

    def __init__(self, config: Config) -> None:
        if not config.loaded:
            config.load()
        self.config = config
        self.logger = logging.getLogger('uvicorn.error')
        self.startup_event = asyncio.Event()
        self.shutdown_event = asyncio.Event()
        self.receive_queue: Queue[LifespanReceiveMessage] = asyncio.Queue()
        self.error_occurred = False
        self.startup_failed = False
        self.shutdown_failed = False
        self.should_exit = False
        self.state: dict[str, Any] = {}

    async def startup(self) -> None:
        pass

    async def shutdown(self) -> None:
        pass

    async def main(self) -> None:
        pass

    async def send(self, message: LifespanSendMessage) -> None:
        pass

    async def receive(self) -> LifespanReceiveMessage:
        pass