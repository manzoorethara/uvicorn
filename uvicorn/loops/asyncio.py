from __future__ import annotations
import asyncio
import sys
from collections.abc import Callable

def asyncio_loop_factory(use_subprocess: bool=False) -> Callable[[], asyncio.AbstractEventLoop]:
    pass