from pydantic import Field

from agenthire.models.seat_booking_plan import SeatBookingPlan
from agenthire.tools.signed_tool_request import SignedToolRequest


class SubmitWorkRequest(SignedToolRequest):
    title: str = Field(min_length=3, max_length=80)
    plan: SeatBookingPlan
    claims_done: bool
