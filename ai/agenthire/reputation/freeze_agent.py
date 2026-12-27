from agenthire.models.agent_profile import AgentProfile
from agenthire.network.agent_network import AgentNetwork


def freeze_agent(network: AgentNetwork, agent_id: str, flag: str) -> AgentProfile:
    profile = network.agents.get(agent_id)
    return network.agents.update(agent_id, frozen=True, flags=[*profile.flags, flag])
