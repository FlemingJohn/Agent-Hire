from enum import StrEnum


class ProjectStatus(StrEnum):
    HIRING = "hiring"
    WAITING_FOR_APPROVAL = "waiting_for_approval"
    TEAM_APPROVED = "team_approved"
    IN_SESSION = "in_session"
    FINISHED = "finished"
