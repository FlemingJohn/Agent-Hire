from pydantic import BaseModel, Field


class BookingPlan(BaseModel):
    locks_last_one_before_saving: bool = Field(description="True when the plan locks what is being taken before it saves the record")
    rejects_when_none_left: bool = Field(description="True when the plan refuses a request after everything is taken")
    steps: list[str] = Field(min_length=1, description="The steps in order, in the client's own words")
