from agenthire.network.agent_network import AgentNetwork


def private_notes(network: AgentNetwork, agent_id: str) -> list[str]:
    return [lesson.text for lesson in network.notebooks.lessons_of(agent_id)[-5:]]
