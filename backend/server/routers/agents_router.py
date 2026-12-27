from fastapi import APIRouter, HTTPException, Request

from agenthire.models.agent_profile import AgentProfile

agents_router = APIRouter(prefix="/agents", tags=["agents"])


@agents_router.get("")
def list_agents(request: Request) -> list[AgentProfile]:
    return request.app.state.agenthire.network.agents.everyone()


@agents_router.get("/{agent_id}")
def read_agent(agent_id: str, request: Request) -> AgentProfile:
    profile = request.app.state.agenthire.network.agents.find(agent_id)
    if profile is None:
        raise HTTPException(status_code=404, detail="No agent with this id")
    return profile
