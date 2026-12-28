from pydantic import BaseModel, Field

from agenthire.models.business_question import BusinessQuestion


class QuestionPlan(BaseModel):
    reason: str = Field(description="One short sentence on what the brief leaves open")
    questions: list[BusinessQuestion] = Field(min_length=6, max_length=6)
