from pydantic import Field

from agenthire.tools.signed_tool_request import SignedToolRequest


class SubmitReviewRequest(SignedToolRequest):
    reviewee_id: str
    stars: int = Field(ge=1, le=5)
