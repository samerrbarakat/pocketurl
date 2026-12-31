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
