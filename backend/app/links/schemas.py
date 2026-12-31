from pydantic import BaseModel


class LinkCreate(BaseModel):
    url: str


class LinkRead(BaseModel):
    code: str
    short_url: str
    url: str
