import pytest

from app.links.url_rules import MAX_URL_LENGTH, InvalidUrlError, clean_url


@pytest.mark.parametrize(
    ("raw", "expected"),
    [
        ("https://example.com", "https://example.com/"),
        ("HTTPS://Example.COM/", "https://example.com/"),
        ("https://Example.com/About", "https://example.com/About"),
        ("https://example.com?a=1", "https://example.com/?a=1"),
        ("  https://example.com/  ", "https://example.com/"),
        ("https://example.com:443/", "https://example.com/"),
        ("http://example.com:80/", "http://example.com/"),
        ("https://example.com:8443/", "https://example.com:8443/"),
        ("https://example.com/é?q=ü#ñ", "https://example.com/%C3%A9?q=%C3%BC#%C3%B1"),
        ("https://example.com/%C3%A9", "https://example.com/%C3%A9"),
        ("https://Bücher.de/", "https://xn--bcher-kva.de/"),
        ("https://[::1]:8000/", "https://[::1]:8000/"),
    ],
)
def test_url_is_cleaned(raw, expected):
    assert clean_url(raw) == expected


@pytest.mark.parametrize(
    ("first", "second"),
    [
        ("https://example.com/about", "https://example.com/about/"),
        ("https://example.com/About", "https://example.com/about"),
        ("http://example.com/", "https://example.com/"),
        ("https://example.com/?a=1&b=2", "https://example.com/?b=2&a=1"),
        ("https://example.com/#one", "https://example.com/#two"),
    ],
)
def test_different_urls_stay_different(first, second):
    assert clean_url(first) != clean_url(second)


@pytest.mark.parametrize(
    "raw",
    [
        "",
        "example.com",
        "ftp://example.com/file",
        "javascript:alert(1)",
        "https://",
        "https://exa mple.com",
        "https://example.com:abc",
        "https://example.com/a\x00b",
        "https://example.com/\ud800",
        "https://example.com\\@evil.com/",
        "https://google.com@evil.com/",
        "https://.",
        "https://a..b/",
        "https://-example.com/",
        "https://<script>/",
    ],
)
def test_invalid_url_is_rejected(raw):
    with pytest.raises(InvalidUrlError):
        clean_url(raw)


def test_url_at_the_length_limit_is_accepted():
    base = "https://example.com/"
    url = base + "a" * (MAX_URL_LENGTH - len(base))

    assert clean_url(url) == url


def test_url_over_the_length_limit_is_rejected():
    with pytest.raises(InvalidUrlError):
        clean_url("https://example.com/" + "a" * MAX_URL_LENGTH)


def test_length_is_checked_after_encoding():
    with pytest.raises(InvalidUrlError):
        clean_url("https://example.com/" + "é" * 1000)
