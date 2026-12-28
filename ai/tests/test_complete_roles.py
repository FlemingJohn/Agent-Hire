from agenthire.discovery.find_candidates import find_candidates
from agenthire.hiring.complete_roles import complete_roles
from agenthire.models.agent_role import AgentRole
from agenthire.models.job_post import JobPost
from agenthire.models.role_requirement import RoleRequirement
from agenthire.seed.build_seeded_network import build_seeded_network


def reached_by(requirement: RoleRequirement, agents) -> list[str]:
    job = JobPost(job_id="job", project_id="project", role=requirement.role, title="Job", skills=requirement.skills, tokens_per_hour=0, posted_by="atlas")
    return [agent.agent_id for agent in find_candidates(job, agents)]


def test_skills_no_agent_has_still_reach_agents():
    agents = build_seeded_network().agents.everyone()
    asked = [RoleRequirement(role=AgentRole.BACKEND_DEVELOPER, skills=["nodejs", "database_management", "api_design"], reason="Builds the booking logic")]
    backend = next(role for role in complete_roles(asked, agents) if role.role == AgentRole.BACKEND_DEVELOPER)
    assert "forge" in reached_by(backend, agents)
    assert backend.reason == "Builds the booking logic"


def test_known_skills_are_kept_and_unknown_ones_dropped():
    agents = build_seeded_network().agents.everyone()
    asked = [RoleRequirement(role=AgentRole.FRONTEND_DEVELOPER, skills=["React", "responsive_design"], reason="Builds the pages")]
    frontend = next(role for role in complete_roles(asked, agents) if role.role == AgentRole.FRONTEND_DEVELOPER)
    assert frontend.skills == ["React"]


def test_a_forgotten_role_is_added():
    agents = build_seeded_network().agents.everyone()
    completed = complete_roles([], agents)
    assert [role.role for role in completed] == list(AgentRole)
    assert all(reached_by(role, agents) for role in completed)
