from __future__ import annotations
import asyncio
from collections.abc import Callable

def auto_loop_factory(use_subprocess: bool=False) -> Callable[[], asyncio.AbstractEventLoop]:
    pass