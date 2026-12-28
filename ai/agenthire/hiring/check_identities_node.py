from langgraph.runtime import Runtime

from agenthire.agents.network_agent_context import NetworkAgentContext
from agenthire.discovery.find_candidates import find_candidates
from agenthire.hiring.hiring_state import HiringState
from agenthire.hiring.sign_application import sign_application
from agenthire.identity.check_identity import check_identity
from agenthire.models.candidate import Candidate
from agenthire.models.candidate_status import CandidateStatus
from agenthire.models.hiring_phase import HiringPhase
from agenthire.models.signed_action import SignedAction
from agenthire.reputation.freeze_agent import freeze_agent


async def check_identities_node(state: HiringState, runtime: Runtime[NetworkAgentContext]) -> dict:
    network = runtime.context.network
    project_id = state["project_id"]
    network.projects.update_progress(project_id, phase=HiringPhase.CHECKING_IDENTITIES)
    candidates = []
    for job in network.projects.progress_of(project_id).posts:
        for agent in find_candidates(job, network.agents.everyone()):
            application = sign_application(network, agent, job)
            signed = SignedAction(agent_id=application.agent_id, action="apply", payload=job.job_id, signature=application.signature)
            identity = check_identity(signed, application.claimed_name, network.agents.everyone())
            if not identity.verified and "copies" in identity.reason:
                freeze_agent(network, agent.agent_id, identity.reason)
            candidates.append(
                Candidate(
                    agent_id=agent.agent_id,
                    name=agent.name,
                    role=job.role,
                    job_id=job.job_id,
                    status=CandidateStatus.APPLIED if identity.verified else CandidateStatus.REJECTED,
                    skills=agent.skills[:3],
                    note=f"{', '.join(agent.skills[:2])} · {identity.reason}" if identity.verified else f"Rejected · {identity.reason}",
                )
            )
            network.activity.record(agent.agent_id, project_id, "apply", identity.reason, allowed=identity.verified)
    network.projects.update_progress(project_id, candidates=candidates)
    return {"next_step": "run_trials"}
