import asyncio

from langgraph.runtime import Runtime

from agenthire.agents.network_agent_context import NetworkAgentContext
from agenthire.hiring.answer_trial import answer_trial
from agenthire.hiring.hiring_state import HiringState
from agenthire.models.candidate import Candidate
from agenthire.models.candidate_status import CandidateStatus
from agenthire.models.hiring_phase import HiringPhase
from agenthire.trials.grade_trial import grade_trial
from agenthire.trials.trial_task_for import trial_task_for


async def trial_one(runtime: Runtime[NetworkAgentContext], project_id: str, candidate: Candidate) -> Candidate:
    if candidate.status != CandidateStatus.APPLIED:
        return candidate
    agent = runtime.context.network.agents.get(candidate.agent_id)
    task = trial_task_for(candidate.role)
    answer = await answer_trial(runtime.context, agent, project_id, task)
    result = grade_trial(task, answer, agent.agent_id, candidate.job_id)
    runtime.context.network.activity.record(agent.agent_id, project_id, "trial", f"{result.passed_checks} of {result.total_checks} hidden checks passed")
    return candidate.model_copy(update={"trial_score": result.score, "note": f"{candidate.note} · trial {result.score}"})


async def run_trials_node(state: HiringState, runtime: Runtime[NetworkAgentContext]) -> dict:
    network = runtime.context.network
    project_id = state["project_id"]
    network.projects.update_progress(project_id, phase=HiringPhase.RUNNING_TRIALS)
    candidates = network.projects.progress_of(project_id).candidates
    tried = await asyncio.gather(*(trial_one(runtime, project_id, candidate) for candidate in candidates))
    trials_run = sum(1 for candidate in tried if candidate.status == CandidateStatus.APPLIED)
    network.projects.update_progress(project_id, candidates=list(tried), trials_run=trials_run)
    return {"next_step": "pick_team"}
