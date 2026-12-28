from pydantic import BaseModel, Field

from agenthire.models.question_verdict import QuestionVerdict


class QuestionReview(BaseModel):
    reason: str = Field(description="One short sentence on which question matters most")
    verdicts: list[QuestionVerdict]
