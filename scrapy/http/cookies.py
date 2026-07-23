from __future__ import annotations

import re
import time
from http.cookiejar import Cookie, CookiePolicy, DefaultCookiePolicy
from http.cookiejar import CookieJar as _CookieJar
from typing import TYPE_CHECKING, Any, cast

from scrapy.utils.httpobj import urlparse_cached
from scrapy.utils.python import to_unicode

if TYPE_CHECKING:
    from collections.abc import Iterator, Sequence

    from typing_extensions import Self

    from scrapy import Request
    from scrapy.http import Response


IPV4_RE = re.compile(r"\.\d+$", re.ASCII)


class CookieJar:
    def __init__(
        self,
        policy: CookiePolicy | None = None,
        check_expired_frequency: int = 10000,
    ):
        self.policy: CookiePolicy = policy or DefaultCookiePolicy()
        self.jar: _CookieJar = _CookieJar(self.policy)
        self.jar._cookies_lock = _DummyLock()  # type: ignore[attr-defined]
        self.check_expired_frequency: int = check_expired_frequency
        self.processed: int = 0

    def extract_cookies(self, response: Response, request: Request) -> None:
        pass

    def add_cookie_header(self, request: Request) -> None:
        pass

    @property
    def _cookies(self) -> dict[str, dict[str, dict[str, Cookie]]]:
        pass

    def clear_session_cookies(self) -> None:
        pass

    def clear(
        self,
        domain: str | None = None,
        path: str | None = None,
        name: str | None = None,
    ) -> None:
        self.jar.clear(domain, path, name)

    def __iter__(self) -> Iterator[Cookie]:
        return iter(self.jar)

    def __len__(self) -> int:
        return len(self.jar)

    def set_policy(self, pol: CookiePolicy) -> None:
        pass

    def make_cookies(self, response: Response, request: Request) -> Sequence[Cookie]:
        pass

    def set_cookie(self, cookie: Cookie) -> None:
        pass

    def set_cookie_if_ok(self, cookie: Cookie, request: Request) -> None:
        pass


def potential_domain_matches(domain: str) -> list[str]:
    pass


class _DummyLock:
    def acquire(self) -> None:
        pass

    def release(self) -> None:
        pass


class WrappedRequest:

    def __init__(self, request: Request):
        self.request = request

    def get_full_url(self) -> str:
        pass

    def get_host(self) -> str:
        pass

    def get_type(self) -> str:
        pass

    def is_unverifiable(self) -> bool:
        pass

    @property
    def full_url(self) -> str:
        pass

    @property
    def host(self) -> str:
        pass

    @property
    def type(self) -> str:
        pass

    @property
    def unverifiable(self) -> bool:
        pass

    @property
    def origin_req_host(self) -> str:
        pass

    def has_header(self, name: str) -> bool:
        pass

    def get_header(self, name: str, default: str | None = None) -> str | None:
        pass

    def header_items(self) -> list[tuple[str, list[str]]]:
        pass

    def add_unredirected_header(self, name: str, value: str) -> None:
        pass


class WrappedResponse:
    def __init__(self, response: Response):
        self.response = response

    def info(self) -> Self:
        return self

    def get_all(self, name: str, default: Any = None) -> list[str]:
        pass
