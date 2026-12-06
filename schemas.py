from pydantic import BaseModel

class UrlCreate(BaseModel):
    original_url: str

class UrlResponse(BaseModel):
    short_url: str
    original_url: str
