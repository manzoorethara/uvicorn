from __future__ import annotations
import asyncio
import sys
from collections.abc import Callable, Coroutine
from typing import Any, TypeVar
__all__ = ['asyncio_run', 'iscoroutinefunction']
if sys.version_info >= (3, 14):
    from inspect import iscoroutinefunction
else:
    from asyncio import iscoroutinefunction
_T = TypeVar('_T')
if sys.version_info >= (3, 12):
    asyncio_run = asyncio.run
elif sys.version_info >= (3, 11):

    def asyncio_run(main: Coroutine[Any, Any, _T], *, debug: bool=False, loop_factory: Callable[[], asyncio.AbstractEventLoop] | None=None) -> _T:
        pass
else:

    def asyncio_run(main: Coroutine[Any, Any, _T], *, debug: bool=False, loop_factory: Callable[[], asyncio.AbstractEventLoop] | None=None) -> _T:
        pass

    def _cancel_all_tasks(loop: asyncio.AbstractEventLoop) -> None:
        pass