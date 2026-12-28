from agenthire.kickoff.ask_for_structure import ask_for_structure
from agenthire.kickoff.kickoff_context import KickoffContext
from agenthire.kickoff.meeting_briefing_for import meeting_briefing_for
from agenthire.kickoff.team_member_with import asker_for
from agenthire.models.agent_role import AgentRole
from agenthire.models.business_question import BusinessQuestion
from agenthire.models.covered_subject import CoveredSubject
from agenthire.models.meeting_topic import MeetingTopic
from agenthire.models.question_search import QuestionSearch
from agenthire.prompts.load_prompt import load_prompt


async def find_new_question(context: KickoffContext, project_id: str, topic: MeetingTopic, speaker_id: str, line: str, known: list[str]) -> BusinessQuestion | None:
    network = context.network
    listener = asker_for(network.projects.get(project_id), AgentRole.PROJECT_MANAGER, speaker_id)
    if listener is None or topic == MeetingTopic.DONE:
        return None
    briefing = meeting_briefing_for(
        network,
        project_id,
        listener.agent_id,
        covered_subjects=list(CoveredSubject),
        known_questions=known,
        current_speaker=network.agents.get(speaker_id).name,
        current_line=line,
    )
    found = await ask_for_structure(context, listener.agent_id, project_id, "find_question", load_prompt("meeting", "find_question"), briefing, QuestionSearch)
    if found is None or not found.question.strip() or not found.new_point.strip() or found.who_it_affects == "nobody at the client":
        return None
    return BusinessQuestion(topic=topic, asked_by=found.asked_by, question=found.question.strip(), changes_the_build=found.new_point)
