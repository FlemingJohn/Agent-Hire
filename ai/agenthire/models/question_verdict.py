from pydantic import BaseModel, Field


class QuestionVerdict(BaseModel):
    number: int
    already_answered_by: str = Field(description="The exact words from the brief or the meeting that answer it, or empty")
    harm_if_ignored: str = Field(description="What goes wrong for the client's users or business")
    score: int = Field(ge=1, le=10)
