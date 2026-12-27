from agenthire.models.hiring_phase import HiringPhase
from server.application_state import ApplicationState
from server.graph_configuration import graph_configuration


async def run_hiring(state: ApplicationState, project_id: str, graph_input) -> None:
    try:
        await state.hiring_graph.ainvoke(graph_input, graph_configuration(project_id), context=state.hiring_context())
    except Exception as error:
        state.network.projects.update_progress(project_id, phase=HiringPhase.FAILED, problem=f"{type(error).__name__}: {error}"[:400])
