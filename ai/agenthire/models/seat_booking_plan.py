from pydantic import BaseModel, Field


class SeatBookingPlan(BaseModel):
    locks_seat_before_saving: bool
    rejects_when_full: bool
    steps: list[str] = Field(min_length=1)
