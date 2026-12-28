from agenthire.kickoff.ask_for_structure import ask_for_structure
from agenthire.kickoff.kickoff_context import KickoffContext
from agenthire.kickoff.meeting_transcript import meeting_transcript
from agenthire.kickoff.question_rules import already_covered
from agenthire.kickoff.team_member_with import asker_for
from agenthire.models.agent_role import AgentRole
from agenthire.models.business_question import BusinessQuestion
from agenthire.models.meeting_topic import MeetingTopic
from agenthire.models.question_search import QuestionSearch
from agenthire.prompts.load_prompt import load_prompt


async def find_new_question(context: KickoffContext, project_id: str, topic: MeetingTopic, speaker_id: str, line: str, known: list[str]) -> BusinessQuestion | None:
    network = context.network
    project = network.projects.get(project_id)
    listener = asker_for(project, AgentRole.PROJECT_MANAGER, speaker_id)
    if listener is None or topic == MeetingTopic.DONE:
        return None
    prompt = load_prompt(
        "meeting",
        "find_question",
        brief=project.brief_text,
        transcript=meeting_transcript(network.sessions.view(project_id)),
        known="\n".join(f"- {question}" for question in known) or "None yet.",
        speaker_name=network.agents.get(speaker_id).name,
        line=line,
        already_covered=already_covered,
    )
    found = await ask_for_structure(context, listener.agent_id, project_id, "find_question", prompt, QuestionSearch)
    if found is None or not found.question.strip() or not found.new_point.strip() or found.who_it_affects == "nobody at the client":
        return None
    return BusinessQuestion(topic=topic, asked_by=found.asked_by, question=found.question.strip(), changes_the_build=found.new_point)
