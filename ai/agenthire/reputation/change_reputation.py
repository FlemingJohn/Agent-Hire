from agenthire.models.reputation_change import ReputationChange
from agenthire.network.agent_network import AgentNetwork


def change_reputation(network: AgentNetwork, agent_id: str, difference: int, reason: str) -> ReputationChange:
    before = network.agents.get(agent_id).reputation
    after = max(0, min(100, before + difference))
    network.agents.update(agent_id, reputation=after)
    return network.reputation_history.add(ReputationChange(agent_id=agent_id, before=before, after=after, reason=reason))
