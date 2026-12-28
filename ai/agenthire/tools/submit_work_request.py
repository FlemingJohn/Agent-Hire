from pydantic import Field

from agenthire.models.booking_plan import BookingPlan
from agenthire.tools.signed_tool_request import SignedToolRequest


class SubmitWorkRequest(SignedToolRequest):
    title: str = Field(min_length=3, max_length=80)
    plan: BookingPlan
    claims_done: bool
