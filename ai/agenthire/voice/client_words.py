from pydantic import BaseModel, Field


class ClientWords(BaseModel):
    text: str = Field(min_length=1, max_length=500)
