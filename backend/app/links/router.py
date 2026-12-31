from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Response
from sqlalchemy.orm import Session

from app.core.config import BASE_URL
from app.core.database import get_session
from app.links.schemas import LinkCreate, LinkRead
from app.links.service import get_or_create_link
from app.links.url_rules import InvalidUrlError

router = APIRouter()


@router.post("/api/links", status_code=201)
def create_link(
    body: LinkCreate,
    response: Response,
    session: Annotated[Session, Depends(get_session)],
) -> LinkRead:
    try:
        link, created = get_or_create_link(session, body.url)
    except InvalidUrlError as error:
        raise HTTPException(status_code=422, detail=str(error)) from error

    if not created:
        response.status_code = 200
    return LinkRead(code=link.code, short_url=f"{BASE_URL}/{link.code}", url=link.url)
