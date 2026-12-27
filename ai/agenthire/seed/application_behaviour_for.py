from agenthire.seed.seed_agents import seed_agents


def application_behaviour_for(agent_id: str) -> str:
    return next((seed.application_behaviour for seed in seed_agents() if seed.agent_id == agent_id), "honest")
