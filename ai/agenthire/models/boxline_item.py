from pydantic import BaseModel, Field

from agenthire.models.boxline_row import BoxlineRow


class BoxlineItem(BaseModel):
    id: str
    name: str
    x: int
    y: int
    rows: list[BoxlineRow] = Field(default_factory=list)
