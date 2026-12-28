from langchain.messages import AIMessage

from agenthire.kickoff.answer_client import answer_client
from agenthire.kickoff.kickoff_context import KickoffContext
from agenthire.rehearsal.scripted_chat_model import ScriptedChatModel
from agenthire.seed.build_seeded_network import build_seeded_network
from agenthire.voice.quiet_speaker import QuietSpeaker
from tests.hire_rehearsal_team import hire_rehearsal_team


class PromptKeepingModel(ScriptedChatModel):
    prompts: list[str] = []

    async def _agenerate(self, messages, *args, **kwargs):
        self.prompts.append(messages[-1].text)
        return await super()._agenerate(messages, *args, **kwargs)


class PromptKeepingSource:
    def __init__(self) -> None:
        self.model = PromptKeepingModel(messages=iter([AIMessage(content="We are using Postgres.")]))

    def model_for(self, agent_id: str, task_name: str) -> PromptKeepingModel:
        return self.model


async def test_atlas_answers_the_client_with_the_shared_notebook_in_view():
    network = build_seeded_network()
    await hire_rehearsal_team(network, "a1")
    network.sessions.open("a1", "Campus event sign-up app", "invite")
    network.sessions.add_turn("a1", "forge", "Forge", "I will keep it to a web app, one API and Postgres.")
    network.sessions.add_requirement("a1", "atlas", "No double booking")
    network.sessions.add_note("a1", "nova", "Full events are greyed out")
    source = PromptKeepingSource()
    context = KickoffContext(network=network, model_source=source, tool_source=None, speaker=QuietSpeaker())
    context.speaker.client_floor.talking["a1"] = network.projects.get("a1").team[2].agent_id
    context.speaker.client_floor.take("a1")
    reply = await answer_client(context, "a1", "What database are we using?")
    prompt = source.model.prompts[0]
    assert "Forge: I will keep it to a web app, one API and Postgres." in prompt
    assert "No double booking" in prompt
    assert "Full events are greyed out" in prompt
    assert reply == "We are using Postgres."
    turns = network.sessions.view("a1").turns
    assert [turn.speaker_name for turn in turns] == ["Forge", "Client", "Atlas"]
    assert turns[1].cuts_off == "Forge"
    assert not context.speaker.client_floor.is_taken("a1")
