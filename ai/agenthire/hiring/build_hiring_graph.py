from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import END, START, StateGraph

from agenthire.agents.network_agent_context import NetworkAgentContext
from agenthire.hiring.check_identities_node import check_identities_node
from agenthire.hiring.hiring_state import HiringState
from agenthire.hiring.paused_node import paused_node
from agenthire.hiring.pick_team_node import pick_team_node
from agenthire.hiring.post_jobs_node import post_jobs_node
from agenthire.hiring.read_brief_node import read_brief_node
from agenthire.hiring.route_hiring import route_hiring
from agenthire.hiring.run_trials_node import run_trials_node
from agenthire.hiring.wait_for_approval_node import wait_for_approval_node


def build_hiring_graph(checkpointer: InMemorySaver):
    graph = StateGraph(HiringState, context_schema=NetworkAgentContext)
    steps = {
        "read_brief": read_brief_node,
        "post_jobs": post_jobs_node,
        "check_identities": check_identities_node,
        "run_trials": run_trials_node,
        "pick_team": pick_team_node,
        "wait_for_approval": wait_for_approval_node,
        "paused": paused_node,
    }
    for name, node in steps.items():
        graph.add_node(name, node)
    destinations = {name: name for name in steps} | {"end": END}
    graph.add_conditional_edges(START, route_hiring, destinations)
    for name in steps:
        graph.add_conditional_edges(name, route_hiring, destinations)
    return graph.compile(checkpointer=checkpointer, name="hiring")
