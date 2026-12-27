from pydantic import BaseModel


class HiddenCheck(BaseModel):
    question_id: str
    accepted_answers: list[str]
