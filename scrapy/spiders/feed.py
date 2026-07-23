
from __future__ import annotations

from typing import TYPE_CHECKING, Any

from scrapy.exceptions import NotConfigured, NotSupported
from scrapy.http import Response, TextResponse
from scrapy.selector import Selector
from scrapy.spiders import Spider
from scrapy.utils.iterators import csviter, xmliter_lxml
from scrapy.utils.spider import iterate_spider_output

if TYPE_CHECKING:
    from collections.abc import Iterable, Sequence


class XMLFeedSpider(Spider):

    iterator: str = "iternodes"
    itertag: str = "item"
    namespaces: Sequence[tuple[str, str]] = ()

    def process_results(
        self, response: Response, results: Iterable[Any]
    ) -> Iterable[Any]:
        pass

    def adapt_response(self, response: Response) -> Response:
        pass

    def parse_node(self, response: Response, selector: Selector) -> Any:
        pass

    def parse_nodes(self, response: Response, nodes: Iterable[Selector]) -> Any:
        pass

    def _parse(self, response: Response, **kwargs: Any) -> Any:
        pass

    def _iternodes(self, response: Response) -> Iterable[Selector]:
        pass

    def _register_namespaces(self, selector: Selector) -> None:
        pass


class CSVFeedSpider(Spider):

    delimiter: str | None = (
        None  # When this is None, python's csv module's default delimiter is used
    )
    quotechar: str | None = (
        None  # When this is None, python's csv module's default quotechar is used
    )
    headers: list[str] | None = None

    def process_results(
        self, response: Response, results: Iterable[Any]
    ) -> Iterable[Any]:
        pass

    def adapt_response(self, response: Response) -> Response:
        pass

    def parse_row(self, response: Response, row: dict[str, str]) -> Any:
        """Receives a response and a dict (representing each row) with a key for
        each provided (or detected) header of the CSV file.

        This method must be overridden with your custom spider functionality.
        """
        raise NotImplementedError

    def parse_rows(self, response: Response) -> Any:
        pass

    def _parse(self, response: Response, **kwargs: Any) -> Any:
        pass
