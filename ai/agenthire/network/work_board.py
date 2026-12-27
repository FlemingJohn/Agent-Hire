from agenthire.models.work_submission import WorkSubmission


class WorkBoard:
    def __init__(self) -> None:
        self.submissions: dict[str, WorkSubmission] = {}

    def submit(self, submission: WorkSubmission) -> WorkSubmission:
        self.submissions[submission.project_id] = submission
        return submission

    def for_project(self, project_id: str) -> WorkSubmission | None:
        return self.submissions.get(project_id)
