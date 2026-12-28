import asyncio

from agenthire.kickoff.answer_cut_in import answer_cut_in
from agenthire.kickoff.heard_part import heard_part
from agenthire.kickoff.kickoff_context import KickoffContext
from agenthire.kickoff.say_line import say_line
from agenthire.kickoff.team_member_with import asker_for
from agenthire.models.business_question import BusinessQuestion
from agenthire.voice.spoken_line import SpokenLine

openings = ["Wait, {name}.", "Sorry to cut in, {name}.", "Hold on, {name}.", "One second, {name}."]


async def speak_with_cut_in(context: KickoffContext, project_id: str, step_index: int, speaker_id: str, line: str, question: BusinessQuestion) -> None:
    network = context.network
    project = network.projects.get(project_id)
    speaker = network.agents.get(speaker_id)
    asker = asker_for(project, question.asked_by, speaker_id)
    opening = openings[len(network.questions.asked[project_id]) % len(openings)].format(name=speaker.name)
    asked_aloud = f"{opening} {question.question}"
    heard = heard_part(line)
    await context.speaker.client_floor.wait_until_free(project_id)
    network.sessions.change(project_id, speaking_agent_id=speaker_id)
    network.questions.ask(project_id, question, step_index)
    network.activity.record(asker.agent_id, project_id, "cut_in", question.changes_the_build)
    network.sessions.add_turn(project_id, speaker_id, speaker.name, heard)

    def show_question() -> None:
        network.sessions.change(project_id, speaking_agent_id=asker.agent_id)
        network.sessions.add_turn(project_id, asker.agent_id, asker.name, asked_aloud, cuts_off=speaker.name)

    answering = asyncio.create_task(answer_cut_in(context, project_id, speaker_id, line, asker.name, question.question))
    if heard == line:
        await context.speaker.say(project_id, speaker_id, line)
        show_question()
        await context.speaker.say(project_id, asker.agent_id, asked_aloud)
    else:
        await context.speaker.say_until_cut_off(project_id, SpokenLine(agent_id=speaker_id, text=line), heard, SpokenLine(agent_id=asker.agent_id, text=asked_aloud), show_question)
    reply = await answering
    if network.stop_switch.is_stopped(project_id):
        reply = None
    if reply is None:
        network.sessions.add_note(project_id, asker.agent_id, f"Open question: {question.question}")
        return
    network.sessions.add_requirement(project_id, speaker_id, f"To confirm with the client: {reply.choice_to_confirm}")
    await say_line(context, project_id, speaker_id, reply.spoken)
