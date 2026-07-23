from __future__ import annotations

import logging
import re
from typing import TYPE_CHECKING

from scrapy import Request, Spider, signals
from scrapy.exceptions import IgnoreRequest
from scrapy.utils.decorators import _warn_spider_arg
from scrapy.utils.httpobj import urlparse_cached

if TYPE_CHECKING:
    from typing_extensions import Self

    from scrapy.crawler import Crawler
    from scrapy.statscollectors import StatsCollector


logger = logging.getLogger(__name__)


class OffsiteMiddleware:
    crawler: Crawler

    def __init__(self, stats: StatsCollector):
        self.stats = stats
        self.domains_seen: set[str] = set()

    @classmethod
    def from_crawler(cls, crawler: Crawler) -> Self:
        assert crawler.stats
        o = cls(crawler.stats)
        crawler.signals.connect(o.spider_opened, signal=signals.spider_opened)
        crawler.signals.connect(o.request_scheduled, signal=signals.request_scheduled)
        o.crawler = crawler
        return o

    def spider_opened(self, spider: Spider) -> None:
        pass

    def request_scheduled(self, request: Request, spider: Spider) -> None:
        pass

    @_warn_spider_arg
    def process_request(self, request: Request, spider: Spider | None = None) -> None:
        pass

    def should_follow(self, request: Request, spider: Spider) -> bool:
        pass

    def get_host_regex(self, spider: Spider) -> re.Pattern[str]:
        pass
