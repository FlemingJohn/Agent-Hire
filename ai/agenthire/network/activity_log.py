from datetime import UTC, datetime

from agenthire.models.activity_record import ActivityRecord


class ActivityLog:
    def __init__(self) -> None:
        self.records: list[ActivityRecord] = []

    def record(self, agent_id: str, project_id: str, action: str, reason: str, allowed: bool = True) -> ActivityRecord:
        entry = ActivityRecord(
            agent_id=agent_id,
            project_id=project_id,
            action=action,
            reason=reason,
            allowed=allowed,
            recorded_at=datetime.now(UTC),
        )
        self.records.append(entry)
        return entry

    def for_project(self, project_id: str) -> list[ActivityRecord]:
        return [entry for entry in self.records if entry.project_id == project_id]
