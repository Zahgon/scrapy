import random
from typing import Any
from urllib.parse import urlencode

from twisted.web.resource import Resource
from twisted.web.server import Request, Site


class Root(Resource):
    isLeaf = True

    def getChild(self, path: str, request: Request) -> Resource:
        pass

    def render(self, request: Request) -> bytes:
        pass


def _getarg(
    request: Request, name: bytes, default: Any = None, type_: type = str
) -> Any:
    pass


if __name__ == "__main__":
    from twisted.internet import reactor

    root = Root()  # type: ignore[no-untyped-call]
    factory = Site(root)
    httpPort = reactor.listenTCP(8998, Site(root))

    def _print_listening() -> None:
        pass

    reactor.callWhenRunning(_print_listening)
    reactor.run()
