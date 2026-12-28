from langchain.messages import HumanMessage

from agenthire.agents.build_network_agent import build_network_agent
from agenthire.kickoff.kickoff_context import KickoffContext
from agenthire.kickoff.meeting_transcript import meeting_transcript
from agenthire.kickoff.private_notes import private_notes
from agenthire.models.lesson_writing import LessonWriting
from agenthire.prompts.load_prompt import load_prompt
from agenthire.seed.persona_for import persona_for


async def write_lessons(context: KickoffContext, project_id: str, agent_id: str) -> list[str]:
    network = context.network
    project = network.projects.get(project_id)
    agent = network.agents.get(agent_id)
    view = network.sessions.view(project_id)
    team_turns = [turn for turn in view.turns if turn.speaker_id != "client"]
    prompt = load_prompt(
        "meeting",
        "write_lessons",
        agent_name=agent.name,
        role_title=agent.role.value.replace("_", " "),
        persona=persona_for(agent_id),
        transcript=meeting_transcript(view.model_copy(update={"turns": team_turns})),
        work_checks="\n".join(f"- {check.test_name}: {'passed' if check.passed else 'failed'}" for check in view.work_checks) or "No tests were run.",
        private_notes=private_notes(network, agent_id),
    )
    writer = build_network_agent(context, agent_id, project_id, "write_lessons", prompt, response_format=LessonWriting)
    result = await writer.ainvoke({"messages": [HumanMessage(content="Write in your private notebook now.")]})
    writing = result.get("structured_response")
    known = {lesson.text.casefold() for lesson in network.notebooks.lessons_of(agent_id)}
    kept = [text for text in writing.lessons if text.casefold() not in known and project.name.casefold() not in text.casefold()] if writing else []
    for text in kept:
        network.notebooks.write(agent_id, text)
    return kept
