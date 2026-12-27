import asyncio

from langgraph.checkpoint.memory import InMemorySaver

from agenthire.agents.network_agent_context import NetworkAgentContext
from agenthire.hiring.build_hiring_graph import build_hiring_graph
from agenthire.kickoff.build_kickoff_graph import build_kickoff_graph
from agenthire.kickoff.kickoff_context import KickoffContext
from agenthire.language_model.model_source import ModelSource
from agenthire.network.agent_network import AgentNetwork
from agenthire.tools.tool_source import ToolSource
from agenthire.voice.session_speaker import SessionSpeaker


class ApplicationState:
    def __init__(self, network: AgentNetwork, model_source: ModelSource, tool_source: ToolSource, speaker: SessionSpeaker, voice_enabled: bool, rehearsal: bool) -> None:
        self.network = network
        self.model_source = model_source
        self.tool_source = tool_source
        self.speaker = speaker
        self.voice_enabled = voice_enabled
        self.rehearsal = rehearsal
        self.hiring_graph = build_hiring_graph(InMemorySaver())
        self.kickoff_graph = build_kickoff_graph(InMemorySaver())
        self.background_tasks: set[asyncio.Task] = set()

    def hiring_context(self) -> NetworkAgentContext:
        return NetworkAgentContext(network=self.network, model_source=self.model_source)

    def kickoff_context(self) -> KickoffContext:
        return KickoffContext(network=self.network, model_source=self.model_source, tool_source=self.tool_source, speaker=self.speaker)

    def run_in_background(self, work) -> None:
        task = asyncio.create_task(work)
        self.background_tasks.add(task)
        task.add_done_callback(self.background_tasks.discard)
