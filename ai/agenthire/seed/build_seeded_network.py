from agenthire.models.agent_profile import AgentProfile
from agenthire.network.agent_network import AgentNetwork
from agenthire.seed.seed_agents import seed_agents


def build_seeded_network() -> AgentNetwork:
    network = AgentNetwork()
    for seed in seed_agents():
        key_pair = network.key_ring.create_for(seed.agent_id)
        network.agents.register(
            AgentProfile(public_key=key_pair.public_key, **seed.model_dump(exclude={"persona", "application_behaviour"}))
        )
    return network
