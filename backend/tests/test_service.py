import pytest
from sqlalchemy import func, select

from app.links import queries, service
from app.links.models import Link
from app.links.service import CODE_CHARACTERS, get_or_create_link
from app.links.url_rules import InvalidUrlError


def count_links(session):
    return session.scalar(select(func.count()).select_from(Link))


def test_new_url_gets_a_link(session):
    link, created = get_or_create_link(session, "https://Example.com")

    assert created
    assert link.url == "https://example.com/"
    assert len(link.code) == 6
    assert set(link.code) <= set(CODE_CHARACTERS)


def test_same_url_returns_the_existing_link(session):
    first, _ = get_or_create_link(session, "https://example.com")
    second, created = get_or_create_link(session, "HTTPS://EXAMPLE.COM:443/")

    assert not created
    assert second.code == first.code
    assert count_links(session) == 1


def test_different_urls_get_different_links(session):
    first, _ = get_or_create_link(session, "https://example.com/about")
    second, _ = get_or_create_link(session, "https://example.com/about/")

    assert first.code != second.code


@pytest.mark.parametrize("url", ["example.com", "http://localhost:8000/k7mq2x"])
def test_rejected_url_is_not_saved(session, url):
    with pytest.raises(InvalidUrlError):
        get_or_create_link(session, url)

    assert count_links(session) == 0


def test_taken_code_is_replaced_by_another(session, monkeypatch):
    codes = iter(["aaaaaa", "aaaaaa", "bbbbbb"])
    monkeypatch.setattr(service, "generate_code", lambda: next(codes))

    first, _ = get_or_create_link(session, "https://example.com/one")
    second, created = get_or_create_link(session, "https://example.com/two")

    assert first.code == "aaaaaa"
    assert second.code == "bbbbbb"
    assert created


def test_gives_up_when_every_code_is_taken(session, monkeypatch):
    monkeypatch.setattr(service, "generate_code", lambda: "aaaaaa")
    get_or_create_link(session, "https://example.com/one")

    with pytest.raises(RuntimeError):
        get_or_create_link(session, "https://example.com/two")


def test_url_saved_by_another_request_is_reused(session, monkeypatch):
    first, _ = get_or_create_link(session, "https://example.com/")
    real_find = queries.find_link_by_url
    lookups = []

    def find_but_miss_once(session, url):
        lookups.append(url)
        return None if len(lookups) == 1 else real_find(session, url)

    monkeypatch.setattr(queries, "find_link_by_url", find_but_miss_once)

    second, created = get_or_create_link(session, "https://example.com/")

    assert len(lookups) == 2
    assert not created
    assert second.code == first.code
