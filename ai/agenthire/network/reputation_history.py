from agenthire.models.reputation_change import ReputationChange


class ReputationHistory:
    def __init__(self) -> None:
        self.changes: list[ReputationChange] = []

    def add(self, change: ReputationChange) -> ReputationChange:
        self.changes.append(change)
        return change

    def for_agent(self, agent_id: str) -> list[ReputationChange]:
        return [change for change in self.changes if change.agent_id == agent_id]
