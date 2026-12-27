from dataclasses import dataclass

from agenthire.language_model.model_source import ModelSource
from agenthire.network.agent_network import AgentNetwork


@dataclass
class NetworkAgentContext:
    network: AgentNetwork
    model_source: ModelSource
