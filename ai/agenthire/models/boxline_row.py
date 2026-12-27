from pydantic import BaseModel


class BoxlineRow(BaseModel):
    id: str
    text: str
