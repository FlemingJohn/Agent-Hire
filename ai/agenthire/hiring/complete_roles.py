from agenthire.hiring.known_skills_for import known_skills_for
from agenthire.models.agent_profile import AgentProfile
from agenthire.models.agent_role import AgentRole
from agenthire.models.role_requirement import RoleRequirement


def complete_roles(roles: list[RoleRequirement], agents: list[AgentProfile]) -> list[RoleRequirement]:
    asked_for = {requirement.role: requirement for requirement in roles}
    completed = []
    for role in AgentRole:
        available = [agent for agent in agents if agent.role == role and not agent.frozen]
        asked = asked_for.get(role)
        skills = known_skills_for(asked.skills if asked else [], available)
        if skills:
            completed.append(RoleRequirement(role=role, skills=skills, reason=asked.reason if asked else "Every kickoff meeting needs this role"))
    return completed
