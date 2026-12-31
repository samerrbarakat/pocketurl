import re
import string
from ipaddress import IPv6Address
from urllib.parse import quote, urlsplit

import idna

MAX_URL_LENGTH = 2048
DEFAULT_PORTS = {"http": 80, "https": 443}
DOMAIN_PART = re.compile(r"[a-z0-9_]([a-z0-9_-]{0,61}[a-z0-9_])?")


class InvalidUrlError(ValueError):
    pass


def clean_url(raw: str) -> str:
    url = raw.strip()
    if not url.lower().startswith(("http://", "https://")):
        raise InvalidUrlError("The URL must start with http:// or https://.")
    if " " in url or "\\" in url or not url.isprintable():
        raise InvalidUrlError("The URL contains characters that are not allowed.")

    try:
        parts = urlsplit(url)
        port = parts.port
        host = _clean_host(parts.hostname or "", is_ipv6="[" in parts.netloc)
    except ValueError as error:
        raise InvalidUrlError("The URL is not valid.") from error

    if "@" in parts.netloc:
        raise InvalidUrlError("The URL must not contain a username or password.")

    if port is not None and port != DEFAULT_PORTS[parts.scheme]:
        host = f"{host}:{port}"

    cleaned = parts._replace(
        netloc=host,
        path=_encode(parts.path) or "/",
        query=_encode(parts.query),
        fragment=_encode(parts.fragment),
    ).geturl()

    if len(cleaned) > MAX_URL_LENGTH:
        raise InvalidUrlError(f"The URL must be at most {MAX_URL_LENGTH} characters.")
    return cleaned


def _clean_host(host: str, is_ipv6: bool) -> str:
    if is_ipv6:
        return f"[{IPv6Address(host)}]"
    if not host.isascii():
        host = idna.encode(host, uts46=True).decode()
    if len(host) > 253 or not all(DOMAIN_PART.fullmatch(part) for part in host.split(".")):
        raise ValueError("invalid domain")
    return host


def _encode(text: str) -> str:
    return quote(text, safe=string.punctuation)
