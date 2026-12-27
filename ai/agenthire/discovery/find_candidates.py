from agenthire.discovery.skill_overlap import skill_overlap
from agenthire.models.agent_profile import AgentProfile
from agenthire.models.job_post import JobPost


def find_candidates(job: JobPost, registered_agents: list[AgentProfile]) -> list[AgentProfile]:
    suitable = [
        agent
        for agent in registered_agents
        if agent.role == job.role and not agent.frozen and skill_overlap(job.skills, agent.skills) > 0
    ]
    return sorted(suitable, key=lambda agent: skill_overlap(job.skills, agent.skills), reverse=True)
