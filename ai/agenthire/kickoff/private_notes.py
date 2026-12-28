from agenthire.network.agent_network import AgentNetwork


def private_notes(network: AgentNetwork, agent_id: str) -> str:
    latest = network.notebooks.lessons_of(agent_id)[-5:]
    return "\n".join(f"- {lesson.text}" for lesson in latest) or "Nothing yet. This is your first project."
