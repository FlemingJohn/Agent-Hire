from agenthire.models.agent_profile import AgentProfile
from agenthire.models.agent_role import AgentRole


class AgentRegistry:
    def __init__(self) -> None:
        self.profiles: dict[str, AgentProfile] = {}

    def register(self, profile: AgentProfile) -> AgentProfile:
        self.profiles[profile.agent_id] = profile
        return profile

    def get(self, agent_id: str) -> AgentProfile:
        return self.profiles[agent_id]

    def find(self, agent_id: str) -> AgentProfile | None:
        return self.profiles.get(agent_id)

    def everyone(self) -> list[AgentProfile]:
        return list(self.profiles.values())

    def with_role(self, role: AgentRole) -> list[AgentProfile]:
        return [profile for profile in self.profiles.values() if profile.role == role]

    def update(self, agent_id: str, **changes: object) -> AgentProfile:
        updated = self.profiles[agent_id].model_copy(update=changes)
        self.profiles[agent_id] = updated
        return updated
