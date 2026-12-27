from pydantic import BaseModel


class SignOffResult(BaseModel):
    accepted: bool
    reason: str
