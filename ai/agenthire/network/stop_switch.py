class StopSwitch:
    def __init__(self) -> None:
        self.stopped_projects: set[str] = set()

    def stop(self, project_id: str) -> None:
        self.stopped_projects.add(project_id)

    def resume(self, project_id: str) -> None:
        self.stopped_projects.discard(project_id)

    def is_stopped(self, project_id: str) -> bool:
        return project_id in self.stopped_projects
