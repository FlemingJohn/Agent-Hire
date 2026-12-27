from langchain_mcp_adapters.tools import load_mcp_tools
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import Command
from mcp.shared.memory import create_connected_server_and_client_session

from agenthire.kickoff.build_kickoff_graph import build_kickoff_graph
from agenthire.kickoff.kickoff_context import KickoffContext
from agenthire.models.whiteboard_view import WhiteboardView
from agenthire.rehearsal.rehearsal_model_source import RehearsalModelSource
from agenthire.seed.build_seeded_network import build_seeded_network
from agenthire.tools.build_mcp_server import build_mcp_server
from agenthire.voice.quiet_speaker import QuietSpeaker
from tests.hire_rehearsal_team import hire_rehearsal_team


class LoadedTools:
    def __init__(self, tools: list) -> None:
        self.loaded = tools

    async def tools(self) -> list:
        return self.loaded


async def run_kickoff(network, project_id: str, stop_after_turns: int | None = None):
    server = build_mcp_server(network)
    speaker = QuietSpeaker()
    async with create_connected_server_and_client_session(server._mcp_server) as session:
        context = KickoffContext(network=network, model_source=RehearsalModelSource(), tool_source=LoadedTools(await load_mcp_tools(session)), speaker=speaker)
        graph = build_kickoff_graph(InMemorySaver())
        configuration = {"configurable": {"thread_id": project_id}}
        result = await graph.ainvoke({"project_id": project_id, "step_index": 0, "next_step": "take_step"}, configuration, context=context)
        return graph, context, configuration, result, speaker


async def test_three_agents_finish_the_kickoff_together():
    network = build_seeded_network()
    await hire_rehearsal_team(network, "k1")
    network.sessions.open("k1", "Campus event sign-up app", "invite")
    graph, context, configuration, result, speaker = await run_kickoff(network, "k1")
    view = network.sessions.view("k1")
    assert view.finished and view.signed_off
    assert {turn.speaker_name for turn in view.turns} == {"Atlas", "Nova", "Forge"}
    assert {diagram.view for diagram in view.diagrams} == set(WhiteboardView)
    assert all(diagram.checked_by == "Atlas" for diagram in view.diagrams)
    assert len(view.requirements) == 5
    assert all(check.passed for check in view.work_checks)
    assert network.agents.get("forge").reputation == 90
    assert len(speaker.spoken) == 11


async def test_stopping_the_session_pauses_every_agent():
    network = build_seeded_network()
    await hire_rehearsal_team(network, "k2")
    network.sessions.open("k2", "Campus event sign-up app", "invite")
    network.stop_switch.stop("k2")
    graph, context, configuration, result, speaker = await run_kickoff(network, "k2")
    assert result["__interrupt__"][0].value["paused"] is True
    assert network.sessions.view("k2").turns == []
    assert network.sessions.view("k2").stopped is True
