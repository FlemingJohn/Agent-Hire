from agenthire.models.hiring_progress import HiringProgress
from agenthire.models.project import Project


class ProjectRegistry:
    def __init__(self) -> None:
        self.projects: dict[str, Project] = {}
        self.progress: dict[str, HiringProgress] = {}

    def add(self, project: Project, progress: HiringProgress) -> Project:
        self.projects[project.project_id] = project
        self.progress[project.project_id] = progress
        return project

    def get(self, project_id: str) -> Project:
        return self.projects[project_id]

    def update(self, project_id: str, **changes: object) -> Project:
        updated = self.projects[project_id].model_copy(update=changes)
        self.projects[project_id] = updated
        return updated

    def progress_of(self, project_id: str) -> HiringProgress:
        return self.progress[project_id]

    def update_progress(self, project_id: str, **changes: object) -> HiringProgress:
        updated = self.progress[project_id].model_copy(update=changes)
        self.progress[project_id] = updated
        return updated
