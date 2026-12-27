from pydantic import BaseModel


class BriefCreated(BaseModel):
    project_id: str
