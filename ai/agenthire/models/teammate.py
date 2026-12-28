from pydantic import BaseModel


class Teammate(BaseModel):
    name: str
    role: str
    reviewee_id: str
