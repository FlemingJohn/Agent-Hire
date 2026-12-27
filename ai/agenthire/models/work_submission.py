from pydantic import BaseModel

from agenthire.models.seat_booking_plan import SeatBookingPlan


class WorkSubmission(BaseModel):
    project_id: str
    agent_id: str
    title: str
    plan: SeatBookingPlan
    claims_done: bool
