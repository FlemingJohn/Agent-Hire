from langgraph.runtime import Runtime

from agenthire.agents.network_agent_context import NetworkAgentContext
from agenthire.discovery.compute_match_score import compute_match_score
from agenthire.hiring.hiring_state import HiringState
from agenthire.models.candidate_status import CandidateStatus
from agenthire.models.hiring_phase import HiringPhase
from agenthire.models.team_member import TeamMember
from agenthire.models.trial_result import TrialResult


async def pick_team_node(state: HiringState, runtime: Runtime[NetworkAgentContext]) -> dict:
    network = runtime.context.network
    project_id = state["project_id"]
    network.projects.update_progress(project_id, phase=HiringPhase.PICKING_TEAM)
    progress = network.projects.progress_of(project_id)
    scored = []
    for candidate in progress.candidates:
        if candidate.status != CandidateStatus.APPLIED:
            scored.append(candidate)
            continue
        job = next(post for post in progress.posts if post.job_id == candidate.job_id)
        trial = TrialResult(agent_id=candidate.agent_id, job_id=job.job_id, passed_checks=0, total_checks=1, score=candidate.trial_score)
        score = compute_match_score(job, network.agents.get(candidate.agent_id), trial, network.rules)
        scored.append(candidate.model_copy(update={"trust_score": score.total}))
    team = []
    final = []
    for job in progress.posts:
        applicants = sorted(
            (candidate for candidate in scored if candidate.job_id == job.job_id and candidate.status == CandidateStatus.APPLIED),
            key=lambda candidate: candidate.trust_score,
            reverse=True,
        )
        best = applicants[0] if applicants and applicants[0].trial_score > 0 else None
        if best is not None:
            agent = network.agents.get(best.agent_id)
            team.append(
                TeamMember(agent_id=agent.agent_id, name=agent.name, role=job.role, reason=agent.headline, match_score=best.trust_score, tokens_per_hour=agent.tokens_per_hour)
            )
            network.activity.record("atlas", project_id, "pick", f"{agent.name} has the highest trust score for {job.role.value} and passed the trial")
        for candidate in scored:
            if candidate.job_id != job.job_id:
                continue
            if candidate.status == CandidateStatus.APPLIED:
                picked = best is not None and candidate.agent_id == best.agent_id
                candidate = candidate.model_copy(update={"status": CandidateStatus.PICKED if picked else CandidateStatus.NOT_PICKED})
            final.append(candidate)
    network.projects.update_progress(project_id, candidates=final, team=team)
    return {"next_step": "wait_for_approval"}
