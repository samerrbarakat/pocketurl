import pytest
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

from app.links.models import Link


def test_link_is_saved_and_read_back(session):
    session.add(Link(code="k7mq2x", url="https://example.com/"))
    session.commit()
    session.expunge_all()

    link = session.scalar(select(Link).where(Link.code == "k7mq2x"))

    assert link.url == "https://example.com/"


@pytest.mark.parametrize(
    ("code", "url"),
    [
        ("k7mq2x", "https://other.com/"),
        ("aaaaaa", "https://example.com/"),
    ],
    ids=["same code", "same url"],
)
def test_duplicates_are_rejected(session, code, url):
    session.add(Link(code="k7mq2x", url="https://example.com/"))
    session.commit()

    session.add(Link(code=code, url=url))
    with pytest.raises(IntegrityError):
        session.commit()
