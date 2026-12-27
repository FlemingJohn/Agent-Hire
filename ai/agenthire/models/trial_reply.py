from pydantic import BaseModel


class TrialReply(BaseModel):
    question_id: str
    answer: str
