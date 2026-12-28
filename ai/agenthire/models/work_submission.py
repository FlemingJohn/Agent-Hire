from pydantic import BaseModel

from agenthire.models.booking_plan import BookingPlan


class WorkSubmission(BaseModel):
    project_id: str
    agent_id: str
    title: str
    plan: BookingPlan
    claims_done: bool
