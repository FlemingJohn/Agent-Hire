from pydantic import BaseModel


class TrialQuestion(BaseModel):
    question_id: str
    text: str
