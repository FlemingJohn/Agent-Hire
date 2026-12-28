from agenthire.models.agent_profile import AgentProfile


def known_skills_for(wanted_skills: list[str], agents: list[AgentProfile]) -> list[str]:
    known = {skill.casefold() for agent in agents for skill in agent.skills}
    matching = [skill for skill in wanted_skills if skill.casefold() in known]
    if matching or not agents:
        return matching or wanted_skills
    return max(agents, key=lambda agent: agent.reputation).skills[:6]
