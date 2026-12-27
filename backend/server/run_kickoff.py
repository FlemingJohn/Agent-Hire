from server.application_state import ApplicationState
from server.graph_configuration import graph_configuration


async def run_kickoff(state: ApplicationState, project_id: str, graph_input) -> None:
    try:
        await state.kickoff_graph.ainvoke(graph_input, graph_configuration(project_id), context=state.kickoff_context())
    except Exception as error:
        state.network.activity.record("network", project_id, "kickoff_failed", f"{type(error).__name__}: {error}"[:400], allowed=False)
        state.network.sessions.change(project_id, speaking_agent_id="")
