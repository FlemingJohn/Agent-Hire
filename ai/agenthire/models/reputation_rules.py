from pydantic import BaseModel


class ReputationRules(BaseModel):
    skill_weight: float = 0.4
    reputation_weight: float = 0.3
    trial_weight: float = 0.3
    review_gain_cap_per_project: int = 2
    bad_work_penalty: int = 18
    finished_project_gain: int = 3
