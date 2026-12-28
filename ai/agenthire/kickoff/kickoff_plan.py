from agenthire.kickoff.kickoff_step import KickoffStep
from agenthire.models.agent_role import AgentRole
from agenthire.models.meeting_topic import MeetingTopic

manager = AgentRole.PROJECT_MANAGER
frontend = AgentRole.FRONTEND_DEVELOPER
backend = AgentRole.BACKEND_DEVELOPER


def kickoff_plan() -> list[KickoffStep]:
    return [
        KickoffStep(role=manager, prompt_name="state_goal"),
        KickoffStep(role=backend, prompt_name="choose_stack", topic=MeetingTopic.STACK),
        KickoffStep(role=frontend, prompt_name="describe_states", topic=MeetingTopic.PAGE),
        KickoffStep(role=backend, prompt_name="protect_last_one", topic=MeetingTopic.LAST_PLACE),
        KickoffStep(role=manager, prompt_name="define_done", topic=MeetingTopic.DONE),
        KickoffStep(role=backend, prompt_name="draw_architecture", topic=MeetingTopic.SYSTEM_PARTS),
        KickoffStep(role=frontend, prompt_name="draw_class_diagram", topic=MeetingTopic.PEOPLE_AND_RECORDS),
        KickoffStep(role=backend, prompt_name="draw_entity_relationship", topic=MeetingTopic.STORED_DATA),
        KickoffStep(role=backend, prompt_name="submit_work"),
        KickoffStep(role=manager, prompt_name="sign_off"),
        KickoffStep(role=manager, prompt_name="review_team"),
    ]
