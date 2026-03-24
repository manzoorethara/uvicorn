from __future__ import annotations
import asyncio
import logging
import signal
import sys
import warnings
from typing import Any
from gunicorn.arbiter import Arbiter
from gunicorn.workers.base import Worker
from uvicorn._compat import asyncio_run
from uvicorn.config import Config
from uvicorn.server import Server
warnings.warn('The `uvicorn.workers` module is deprecated. Please use `uvicorn-worker` package instead.\nFor more details, see https://github.com/Kludex/uvicorn-worker.', DeprecationWarning)

class UvicornWorker(Worker):
    """
    A worker class for Gunicorn that interfaces with an ASGI consumer callable,
    rather than a WSGI callable.
    """
    CONFIG_KWARGS: dict[str, Any] = {'loop': 'auto', 'http': 'auto'}

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)
        logger = logging.getLogger('uvicorn.error')
        logger.handlers = self.log.error_log.handlers
        logger.setLevel(self.log.error_log.level)
        logger.propagate = False
        logger = logging.getLogger('uvicorn.access')
        logger.handlers = self.log.access_log.handlers
        logger.setLevel(self.log.access_log.level)
        logger.propagate = False
        config_kwargs: dict = {'app': None, 'log_config': None, 'timeout_keep_alive': self.cfg.keepalive, 'timeout_notify': self.timeout, 'callback_notify': self.callback_notify, 'limit_max_requests': self.max_requests, 'forwarded_allow_ips': self.cfg.forwarded_allow_ips}
        if self.cfg.is_ssl:
            ssl_kwargs = {'ssl_keyfile': self.cfg.ssl_options.get('keyfile'), 'ssl_certfile': self.cfg.ssl_options.get('certfile'), 'ssl_keyfile_password': self.cfg.ssl_options.get('password'), 'ssl_version': self.cfg.ssl_options.get('ssl_version'), 'ssl_cert_reqs': self.cfg.ssl_options.get('cert_reqs'), 'ssl_ca_certs': self.cfg.ssl_options.get('ca_certs'), 'ssl_ciphers': self.cfg.ssl_options.get('ciphers')}
            config_kwargs.update(ssl_kwargs)
        if self.cfg.settings['backlog'].value:
            config_kwargs['backlog'] = self.cfg.settings['backlog'].value
        config_kwargs.update(self.CONFIG_KWARGS)
        self.config = Config(**config_kwargs)

    def init_signals(self) -> None:
        pass

    def _install_sigquit_handler(self) -> None:
        """Install a SIGQUIT handler on workers.

        - https://github.com/Kludex/uvicorn/issues/1116
        - https://github.com/benoitc/gunicorn/issues/2604
        """
        pass

    async def _serve(self) -> None:
        pass

    def run(self) -> None:
        pass

    async def callback_notify(self) -> None:
        pass

class UvicornH11Worker(UvicornWorker):
    CONFIG_KWARGS = {'loop': 'asyncio', 'http': 'h11'}