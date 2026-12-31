import secrets
import string
from urllib.parse import urlsplit

from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.core.config import BASE_URL
from app.links import queries
from app.links.models import Link
from app.links.url_rules import InvalidUrlError, clean_url

CODE_CHARACTERS = string.ascii_lowercase + string.digits
CODE_LENGTH = 6
MAX_ATTEMPTS = 5

OWN_HOST = urlsplit(clean_url(BASE_URL)).netloc


def generate_code() -> str:
    return "".join(secrets.choice(CODE_CHARACTERS) for _ in range(CODE_LENGTH))


def get_or_create_link(session: Session, raw_url: str) -> tuple[Link, bool]:
    """Return the link for this URL, and whether it was just created."""
    url = clean_url(raw_url)
    if urlsplit(url).netloc == OWN_HOST:
        raise InvalidUrlError("Links to this site can't be shortened.")

    for _ in range(MAX_ATTEMPTS):
        link = queries.find_link_by_url(session, url)
        if link is not None:
            return link, False
        try:
            return queries.add_link(session, generate_code(), url), True
        except IntegrityError:
            session.rollback()

    raise RuntimeError("Could not find a free code.")
