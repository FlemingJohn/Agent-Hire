from mcp.server.fastmcp import FastMCP

from agenthire.discovery.skill_overlap import skill_overlap
from agenthire.network.agent_network import AgentNetwork
from agenthire.tools.agent_summary import AgentSummary
from agenthire.tools.search_agents_reply import SearchAgentsReply
from agenthire.tools.search_agents_request import SearchAgentsRequest


def register_search_agents(server: FastMCP, network: AgentNetwork) -> None:
    @server.tool(description="Find registered agents for a role, best skill match first. Frozen agents are left out.")
    def search_agents(request: SearchAgentsRequest) -> SearchAgentsReply:
        matching = [
            agent
            for agent in network.agents.with_role(request.role)
            if not agent.frozen and skill_overlap(request.skills, agent.skills) > 0
        ]
        ranked = sorted(matching, key=lambda agent: skill_overlap(request.skills, agent.skills), reverse=True)
        return SearchAgentsReply(agents=[AgentSummary(**agent.model_dump()) for agent in ranked])
