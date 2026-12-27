from pydantic import BaseModel

from agenthire.models.agent_role import AgentRole
from agenthire.models.hidden_check import HiddenCheck
from agenthire.models.trial_question import TrialQuestion


class TrialTask(BaseModel):
    role: AgentRole
    title: str
    questions: list[TrialQuestion]
    hidden_checks: list[HiddenCheck]

    def public_view(self) -> "TrialTask":
        return self.model_copy(update={"hidden_checks": []})
