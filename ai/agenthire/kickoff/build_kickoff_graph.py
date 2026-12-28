from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import END, START, StateGraph

from agenthire.kickoff.finish_node import finish_node
from agenthire.kickoff.kickoff_context import KickoffContext
from agenthire.kickoff.kickoff_state import KickoffState
from agenthire.kickoff.paused_node import paused_node
from agenthire.kickoff.route_kickoff import route_kickoff
from agenthire.kickoff.take_step_node import take_step_node
from agenthire.kickoff.write_lessons_node import write_lessons_node


def build_kickoff_graph(checkpointer: InMemorySaver):
    graph = StateGraph(KickoffState, context_schema=KickoffContext)
    graph.add_node("take_step", take_step_node)
    graph.add_node("finish", finish_node)
    graph.add_node("write_lessons", write_lessons_node)
    graph.add_node("paused", paused_node)
    destinations = {"take_step": "take_step", "finish": "finish", "write_lessons": "write_lessons", "paused": "paused", "end": END}
    graph.add_conditional_edges(START, route_kickoff, destinations)
    for name in ["take_step", "finish", "write_lessons", "paused"]:
        graph.add_conditional_edges(name, route_kickoff, destinations)
    return graph.compile(checkpointer=checkpointer, name="kickoff")
