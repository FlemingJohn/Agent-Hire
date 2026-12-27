from uuid import uuid4

from agenthire.models.hiring_phase import HiringPhase
from agenthire.models.hiring_progress import HiringProgress
from agenthire.models.project import Project
from agenthire.models.project_status import ProjectStatus
from agenthire.models.team_member import TeamMember
from agenthire.network.agent_network import AgentNetwork


def start_attack_project(network: AgentNetwork, name: str, team_ids: list[str]) -> Project:
    project_id = f"test-{uuid4().hex[:8]}"
    team = [
        TeamMember(
            agent_id=agent.agent_id,
            name=agent.name,
            role=agent.role,
            reason="test account for the attack lab",
            match_score=0,
            tokens_per_hour=agent.tokens_per_hour,
        )
        for agent in (network.agents.get(agent_id) for agent_id in team_ids)
    ]
    project = Project(
        project_id=project_id,
        name=name,
        brief_text="Made-up project for the attack lab",
        client_owner_id="owner-test-client",
        status=ProjectStatus.IN_SESSION,
        team=team,
    )
    network.projects.add(project, HiringProgress(project_id=project_id, project_name=name, phase=HiringPhase.APPROVED, team=team))
    for member in team:
        network.escrow.hold(project_id, member.agent_id, member.tokens_per_hour)
    return project
