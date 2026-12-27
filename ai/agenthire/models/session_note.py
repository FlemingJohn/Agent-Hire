from pydantic import BaseModel


class SessionNote(BaseModel):
    author_id: str
    text: str
