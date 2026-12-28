from agenthire.kickoff.ask_for_structure import ask_for_structure
from agenthire.kickoff.kickoff_context import KickoffContext
from agenthire.kickoff.meeting_transcript import meeting_transcript
from agenthire.kickoff.private_notes import private_notes
from agenthire.models.lesson_writing import LessonWriting
from agenthire.models.meeting_briefing import MeetingBriefing
from agenthire.prompts.load_prompt import load_prompt
from agenthire.seed.persona_for import persona_for


async def write_lessons(context: KickoffContext, project_id: str, agent_id: str) -> list[str]:
    network = context.network
    project = network.projects.get(project_id)
    agent = network.agents.get(agent_id)
    view = network.sessions.view(project_id)
    prompt = load_prompt("meeting", "write_lessons", agent_name=agent.name, role_title=agent.role.value.replace("_", " "), persona=persona_for(agent_id))
    briefing = MeetingBriefing(
        transcript=meeting_transcript([turn for turn in view.turns if turn.speaker_id != "client"]),
        test_results=[f"{check.test_name}: {'passed' if check.passed else 'failed'}" for check in view.work_checks],
        private_notebook=private_notes(network, agent_id),
    )
    writing = await ask_for_structure(context, agent_id, project_id, "write_lessons", prompt, briefing, LessonWriting)
    known = {lesson.text.casefold() for lesson in network.notebooks.lessons_of(agent_id)}
    kept = [text for text in writing.lessons if text.casefold() not in known and project.name.casefold() not in text.casefold()] if writing else []
    for text in kept:
        network.notebooks.write(agent_id, text)
    return kept
