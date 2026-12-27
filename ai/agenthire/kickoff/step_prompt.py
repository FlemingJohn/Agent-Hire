from agenthire.kickoff.kickoff_step import KickoffStep
from agenthire.kickoff.prompt_folder_for import prompt_folder_for
from agenthire.models.agent_role import AgentRole
from agenthire.models.project import Project
from agenthire.network.agent_network import AgentNetwork
from agenthire.prompts.load_prompt import load_prompt
from agenthire.seed.persona_for import persona_for


def step_prompt(network: AgentNetwork, project: Project, step: KickoffStep, agent_id: str) -> str:
    speaker = network.agents.get(agent_id)
    teammates = [member for member in project.team if member.agent_id != agent_id]
    backend = next((member.name for member in project.team if member.role == AgentRole.BACKEND_DEVELOPER), "The backend developer")
    transcript = "\n".join(f"{turn.speaker_name}: {turn.text}" for turn in network.sessions.view(project.project_id).turns)
    values = {
        "agent_name": speaker.name,
        "role_title": speaker.role.value.replace("_", " "),
        "persona": persona_for(agent_id),
        "project_name": project.name,
        "goal": project.goal,
        "teammates": ", ".join(f"{member.name} ({member.role.value.replace('_', ' ')})" for member in teammates),
        "transcript": transcript or "Nobody has spoken yet.",
        "project_id": project.project_id,
        "backend_name": backend,
        "teammate_ids": "\n".join(f"- {member.name}: reviewee_id {member.agent_id}" for member in teammates),
    }
    meeting = load_prompt("meeting", "kickoff", **values)
    instruction = load_prompt(prompt_folder_for(step.role), step.prompt_name, **values)
    return f"{meeting}\n\nYour turn:\n{instruction}"
