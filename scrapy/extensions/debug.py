
from __future__ import annotations

import contextlib
import logging
import signal
import sys
import threading
import traceback
from pdb import Pdb
from typing import TYPE_CHECKING

from scrapy.utils.engine import format_engine_status
from scrapy.utils.trackref import format_live_refs

if TYPE_CHECKING:
    from types import FrameType

    from typing_extensions import Self

    from scrapy.crawler import Crawler


logger = logging.getLogger(__name__)


class StackTraceDump:
    def __init__(self, crawler: Crawler):
        self.crawler: Crawler = crawler
        try:
            signal.signal(signal.SIGUSR2, self.dump_stacktrace)  # type: ignore[attr-defined,unused-ignore]
            signal.signal(signal.SIGQUIT, self.dump_stacktrace)  # type: ignore[attr-defined,unused-ignore]
        except AttributeError:
            pass

    @classmethod
    def from_crawler(cls, crawler: Crawler) -> Self:
        return cls(crawler)

    def dump_stacktrace(self, signum: int, frame: FrameType | None) -> None:
        pass

    def _thread_stacks(self) -> str:
        pass


class Debugger:
    def __init__(self) -> None:
        with contextlib.suppress(AttributeError):
            signal.signal(signal.SIGUSR2, self._enter_debugger)  # type: ignore[attr-defined,unused-ignore]

    def _enter_debugger(self, signum: int, frame: FrameType | None) -> None:
        pass
