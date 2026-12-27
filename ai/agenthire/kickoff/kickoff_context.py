from dataclasses import dataclass

from agenthire.agents.network_agent_context import NetworkAgentContext
from agenthire.tools.tool_source import ToolSource
from agenthire.voice.session_speaker import SessionSpeaker


@dataclass
class KickoffContext(NetworkAgentContext):
    tool_source: ToolSource
    speaker: SessionSpeaker
