from pydantic import BaseModel, Field


class CutInReply(BaseModel):
    reason: str = Field(description="One short sentence on why this is a sensible choice")
    direct_answer: str = Field(max_length=140, description="One short spoken sentence that gives exactly the kind of answer in expected_answer")
    explanation: str = Field(max_length=200, description="One short spoken reason, then a few words that ask the client to confirm")
    choice_to_confirm: str = Field(max_length=200, description="The choice the client must confirm, as one short written requirement")

    @property
    def spoken(self) -> str:
        return f"{self.direct_answer.strip()} {self.explanation.strip()}"
