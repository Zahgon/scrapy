
from __future__ import annotations

from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from scrapy.http import Response



class NotConfigured(Exception):
    pass


class _InvalidOutput(TypeError):
    pass




class IgnoreRequest(Exception):
    pass


class DontCloseSpider(Exception):
    pass


class CloseSpider(Exception):

    def __init__(self, reason: str = "cancelled"):
        super().__init__()
        self.reason = reason


class StopDownload(Exception):

    response: Response | None

    def __init__(self, *, fail: bool = True):
        super().__init__()
        self.fail = fail


class DownloadConnectionRefusedError(Exception):
    pass


class CannotResolveHostError(Exception):
    pass


class DownloadTimeoutError(Exception):
    pass


class DownloadCancelledError(Exception):
    pass


class DownloadFailedError(Exception):
    pass


class ResponseDataLossError(Exception):
    pass


class UnsupportedURLSchemeError(Exception):
    pass




class DropItem(Exception):

    def __init__(self, message: str, log_level: str | None = None):
        super().__init__(message)
        self.log_level = log_level


class NotSupported(Exception):
    pass




class UsageError(Exception):

    def __init__(self, *a: Any, **kw: Any):
        self.print_help = kw.pop("print_help", True)
        super().__init__(*a, **kw)


class ScrapyDeprecationWarning(Warning):
    pass


class ContractFail(AssertionError):
    pass
