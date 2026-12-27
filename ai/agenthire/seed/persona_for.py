from agenthire.seed.seed_agents import seed_agents


def persona_for(agent_id: str) -> str:
    return next((seed.persona for seed in seed_agents() if seed.agent_id == agent_id), "")
