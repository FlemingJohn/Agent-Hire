from pydantic import BaseModel


class AttackStep(BaseModel):
    title: str
    detail: str
