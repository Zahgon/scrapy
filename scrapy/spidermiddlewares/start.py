from __future__ import annotations

from typing import TYPE_CHECKING

from .base import BaseSpiderMiddleware

if TYPE_CHECKING:
    from scrapy.http import Request
    from scrapy.http.response import Response


class StartSpiderMiddleware(BaseSpiderMiddleware):

    def get_processed_request(
        self, request: Request, response: Response | None
    ) -> Request | None:
        if response is None:
            request.meta.setdefault("is_start_request", True)
        return request
