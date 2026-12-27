from server.graph_configuration import graph_configuration


async def is_paused(graph, project_id: str) -> bool:
    snapshot = await graph.aget_state(graph_configuration(project_id))
    return any(interrupt.value.get("paused") for task in snapshot.tasks for interrupt in task.interrupts)
