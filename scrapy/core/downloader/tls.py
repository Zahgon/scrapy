from __future__ import annotations

import logging
import warnings
from typing import TYPE_CHECKING, Any

from OpenSSL import SSL
from service_identity import VerificationError
from service_identity.exceptions import CertificateError
from service_identity.hazmat import (
    DNS_ID,
    IPAddress_ID,
    ServiceID,
    verify_service_identity,
)
from service_identity.pyopenssl import (
    extract_patterns,
    verify_hostname,
    verify_ip_address,
)
from twisted.internet._sslverify import ClientTLSOptions
from twisted.internet.ssl import AcceptableCiphers, TLSVersion

from scrapy.exceptions import ScrapyDeprecationWarning
from scrapy.utils.deprecate import create_deprecated_class

if TYPE_CHECKING:
    from collections.abc import Callable

    from OpenSSL.crypto import X509
    from twisted.protocols.tls import TLSMemoryBIOProtocol


logger = logging.getLogger(__name__)


_openssl_methods: dict[str, int] = {
    "TLS": SSL.SSLv23_METHOD,  # protocol negotiation (recommended)
    "TLSv1.0": SSL.TLSv1_METHOD,  # TLS 1.0 only
    "TLSv1.1": SSL.TLSv1_1_METHOD,  # TLS 1.1 only
    "TLSv1.2": SSL.TLSv1_2_METHOD,  # TLS 1.2 only
}


def __getattr__(name: str) -> Any:
    if name == "DEFAULT_CIPHERS":
        warnings.warn(
            "scrapy.core.downloader.tls.DEFAULT_CIPHERS is deprecated.",
            ScrapyDeprecationWarning,
            stacklevel=2,
        )
        return AcceptableCiphers.fromOpenSSLCipherString("DEFAULT")
    deprecated = {
        "METHOD_TLS": "TLS",
        "METHOD_TLSv10": "TLSv1.0",
        "METHOD_TLSv11": "TLSv1.1",
        "METHOD_TLSv12": "TLSv1.2",
        "openssl_methods": _openssl_methods,
    }
    if name in deprecated:
        warnings.warn(
            f"scrapy.core.downloader.tls.{name} is deprecated.",
            ScrapyDeprecationWarning,
            stacklevel=2,
        )
        return deprecated[name]
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")


_TWISTED_VERSION_MAP: dict[str, TLSVersion] = {
    "TLSv1.0": TLSVersion.TLSv1_0,
    "TLSv1.1": TLSVersion.TLSv1_1,
    "TLSv1.2": TLSVersion.TLSv1_2,
    "TLSv1.3": TLSVersion.TLSv1_3,
}


class _ScrapyClientTLSOptions(ClientTLSOptions):

    def _identityVerifyingInfoCallback(
        self, connection: SSL.Connection, where: int, ret: Any
    ) -> None:
        pass


ScrapyClientTLSOptions = create_deprecated_class(
    "ScrapyClientTLSOptions",
    _ScrapyClientTLSOptions,
    subclass_warn_message="{old} is deprecated.",
    instance_warn_message="{cls} is deprecated.",
)


class _ScrapyClientTLSOptions26(ClientTLSOptions):

    def clientConnectionForTLS(
        self, tlsProtocol: TLSMemoryBIOProtocol
    ) -> SSL.Connection:
        pass

    @staticmethod
    def _verifyCB(
        hostIsDNS: bool, hostnameASCII: str
    ) -> Callable[[SSL.Connection, X509, int, int, int], bool]:
        pass
