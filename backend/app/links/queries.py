from sqlalchemy import select
from sqlalchemy.orm import Session

from app.links.models import Link


def find_link_by_url(session: Session, url: str) -> Link | None:
    return session.scalar(select(Link).where(Link.url == url))


def find_link_by_code(session: Session, code: str) -> Link | None:
    return session.scalar(select(Link).where(Link.code == code))


def add_link(session: Session, code: str, url: str) -> Link:
    link = Link(code=code, url=url)
    session.add(link)
    session.commit()
    return link
