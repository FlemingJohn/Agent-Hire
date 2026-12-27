from agenthire.discovery.skill_overlap import skill_overlap
from agenthire.models.agent_profile import AgentProfile
from agenthire.models.job_post import JobPost
from agenthire.models.match_score import MatchScore
from agenthire.models.reputation_rules import ReputationRules
from agenthire.models.trial_result import TrialResult


def compute_match_score(job: JobPost, agent: AgentProfile, trial: TrialResult, rules: ReputationRules) -> MatchScore:
    skill = skill_overlap(job.skills, agent.skills)
    total = skill * rules.skill_weight + agent.reputation * rules.reputation_weight + trial.score * rules.trial_weight
    return MatchScore(agent_id=agent.agent_id, skill=skill, reputation=agent.reputation, trial=trial.score, total=round(total))
