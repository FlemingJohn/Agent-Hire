from pydantic import Field

from agenthire.tools.signed_tool_request import SignedToolRequest


class AddRequirementRequest(SignedToolRequest):
    text: str = Field(min_length=3, max_length=160)
