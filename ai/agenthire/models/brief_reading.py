from pydantic import BaseModel, Field

from agenthire.models.role_requirement import RoleRequirement


class BriefReading(BaseModel):
    goal: str
    summary: str
    roles: list[RoleRequirement] = Field(min_length=1, max_length=3)
