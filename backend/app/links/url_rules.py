from urllib.parse import urlsplit

MAX_URL_LENGTH = 2048


class InvalidUrlError(ValueError):
    pass


def clean_url(raw: str) -> str:
    url = raw.strip()
    if any(char.isspace() for char in url):
        raise InvalidUrlError("The URL must not contain spaces.")

    try:
        parts = urlsplit(url)
        parts.port  # raises ValueError if the port is not a valid number
    except ValueError as error:
        raise InvalidUrlError("The URL is not valid.") from error

    if parts.scheme not in ("http", "https") or not parts.hostname:
        raise InvalidUrlError("The URL must start with http:// or https:// and have a domain.")

    login, at, host = parts.netloc.rpartition("@")
    cleaned = parts._replace(
        netloc=login + at + host.lower(),
        path=parts.path or "/",
    ).geturl()

    if len(cleaned) > MAX_URL_LENGTH:
        raise InvalidUrlError(f"The URL must be at most {MAX_URL_LENGTH} characters.")
    return cleaned
