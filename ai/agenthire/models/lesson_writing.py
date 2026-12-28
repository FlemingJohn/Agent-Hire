from typing import Annotated

from pydantic import BaseModel, Field


class LessonWriting(BaseModel):
    lessons: list[Annotated[str, Field(min_length=10, max_length=200)]] = Field(max_length=2)
