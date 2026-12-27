from pydantic import BaseModel, Field


class Review(BaseModel):
    reviewer_id: str
    reviewee_id: str
    project_id: str
    stars: int = Field(ge=1, le=5)
