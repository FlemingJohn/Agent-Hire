from pydantic import BaseModel

from agenthire.tools.agent_summary import AgentSummary


class SearchAgentsReply(BaseModel):
    agents: list[AgentSummary]
