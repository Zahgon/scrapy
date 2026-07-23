
from __future__ import annotations

import logging
import socket
import sys
import warnings
from importlib import import_module
from pprint import pformat
from typing import TYPE_CHECKING

from scrapy import signals
from scrapy.exceptions import NotConfigured, ScrapyDeprecationWarning
from scrapy.utils.asyncio import AsyncioLoopingCall, create_looping_call
from scrapy.utils.defer import _schedule_coro
from scrapy.utils.engine import get_engine_status

if TYPE_CHECKING:
    from twisted.internet.task import LoopingCall

    from typing_extensions import Self

    from scrapy.crawler import Crawler


logger = logging.getLogger(__name__)


class MemoryUsage:
    def __init__(self, crawler: Crawler):
        if not crawler.settings.getbool("MEMUSAGE_ENABLED"):
            raise NotConfigured
        try:
            self.resource = import_module("resource")
        except ImportError as exc:
            raise NotConfigured from exc

        self.crawler: Crawler = crawler
        self.warned: bool = False
        self.notify_mails: list[str] = crawler.settings.getlist("MEMUSAGE_NOTIFY_MAIL")
        if self.notify_mails:  # pragma: no cover
            from scrapy.mail import MailSender  # noqa: PLC0415

            warnings.warn(
                "The 'MEMUSAGE_NOTIFY_MAIL' setting is deprecated and will be removed "
                "in a future release. Please use the 'memusage_warning_reached' and 'spider_closed' "
                "signals to implement custom notifications.",
                category=ScrapyDeprecationWarning,
                stacklevel=2,
            )
            self.mail = MailSender.from_crawler(crawler)

        self.limit: int = crawler.settings.getint("MEMUSAGE_LIMIT_MB") * 1024 * 1024
        self.warning: int = crawler.settings.getint("MEMUSAGE_WARNING_MB") * 1024 * 1024
        self.check_interval: float = crawler.settings.getfloat(
            "MEMUSAGE_CHECK_INTERVAL_SECONDS"
        )
        crawler.signals.connect(self.engine_started, signal=signals.engine_started)
        crawler.signals.connect(self.engine_stopped, signal=signals.engine_stopped)

    @classmethod
    def from_crawler(cls, crawler: Crawler) -> Self:
        return cls(crawler)

    def get_virtual_size(self) -> int:
        size: int = self.resource.getrusage(self.resource.RUSAGE_SELF).ru_maxrss
        if sys.platform != "darwin":
            size *= 1024
        return size

    def engine_started(self) -> None:
        pass

    def engine_stopped(self) -> None:
        pass

    def update(self) -> None:
        assert self.crawler.stats
        self.crawler.stats.max_value("memusage/max", self.get_virtual_size())

    def _check_limit(self) -> None:
        pass

    def _check_warning(self) -> None:
        pass

    def _send_report(self, rcpts: list[str], subject: str) -> None:  # pragma: no cover
        pass
