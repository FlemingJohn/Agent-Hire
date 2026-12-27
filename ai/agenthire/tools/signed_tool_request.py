from pydantic import BaseModel, Field


class SignedToolRequest(BaseModel):
    project_id: str
    reason: str = Field(description="Why you are taking this action, in one short sentence")
    agent_id: str = Field(default="", description="Leave empty. The network fills it in.")
    signature: str = Field(default="", description="Leave empty. The network fills it in.")
