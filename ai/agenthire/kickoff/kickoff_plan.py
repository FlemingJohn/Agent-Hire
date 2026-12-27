from agenthire.kickoff.kickoff_step import KickoffStep
from agenthire.models.agent_role import AgentRole

manager = AgentRole.PROJECT_MANAGER
frontend = AgentRole.FRONTEND_DEVELOPER
backend = AgentRole.BACKEND_DEVELOPER


def kickoff_plan() -> list[KickoffStep]:
    return [
        KickoffStep(role=manager, prompt_name="state_goal"),
        KickoffStep(role=backend, prompt_name="choose_stack"),
        KickoffStep(role=frontend, prompt_name="describe_states"),
        KickoffStep(role=backend, prompt_name="lock_seat"),
        KickoffStep(role=manager, prompt_name="define_done"),
        KickoffStep(role=backend, prompt_name="draw_architecture"),
        KickoffStep(role=frontend, prompt_name="draw_class_diagram"),
        KickoffStep(role=backend, prompt_name="draw_entity_relationship"),
        KickoffStep(role=backend, prompt_name="submit_work"),
        KickoffStep(role=manager, prompt_name="sign_off"),
        KickoffStep(role=manager, prompt_name="review_team"),
    ]
