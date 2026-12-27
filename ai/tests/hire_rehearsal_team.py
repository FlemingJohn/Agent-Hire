from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import Command

from agenthire.agents.network_agent_context import NetworkAgentContext
from agenthire.hiring.build_hiring_graph import build_hiring_graph
from agenthire.models.hiring_phase import HiringPhase
from agenthire.models.hiring_progress import HiringProgress
from agenthire.models.project import Project
from agenthire.network.agent_network import AgentNetwork
from agenthire.rehearsal.rehearsal_model_source import RehearsalModelSource


async def hire_rehearsal_team(network: AgentNetwork, project_id: str, approve: bool = True):
    network.projects.add(
        Project(project_id=project_id, name="Campus event sign-up app", brief_text="Students sign up for campus events from their phone.", client_owner_id="client"),
        HiringProgress(project_id=project_id, project_name="Campus event sign-up app", phase=HiringPhase.READING_BRIEF),
    )
    graph = build_hiring_graph(InMemorySaver())
    context = NetworkAgentContext(network=network, model_source=RehearsalModelSource())
    configuration = {"configurable": {"thread_id": project_id}}
    first = await graph.ainvoke({"project_id": project_id, "next_step": "read_brief"}, configuration, context=context)
    if not approve:
        return graph, first
    second = await graph.ainvoke(Command(resume={"approved": True}), configuration, context=context)
    return graph, second
