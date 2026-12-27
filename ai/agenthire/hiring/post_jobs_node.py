from langgraph.runtime import Runtime

from agenthire.agents.network_agent_context import NetworkAgentContext
from agenthire.discovery.find_candidates import find_candidates
from agenthire.hiring.hiring_state import HiringState
from agenthire.models.hiring_phase import HiringPhase
from agenthire.models.job_post import JobPost


async def post_jobs_node(state: HiringState, runtime: Runtime[NetworkAgentContext]) -> dict:
    network = runtime.context.network
    project_id = state["project_id"]
    network.projects.update_progress(project_id, phase=HiringPhase.POSTING_JOBS)
    posts = []
    for requirement in network.projects.progress_of(project_id).roles:
        draft = JobPost(
            job_id=f"{project_id}-{requirement.role.value}",
            project_id=project_id,
            role=requirement.role,
            title=f"Need a {requirement.role.value.replace('_', ' ')}",
            skills=requirement.skills,
            tokens_per_hour=0,
            posted_by="atlas",
        )
        reached = find_candidates(draft, network.agents.everyone())
        rate = round(sum(agent.tokens_per_hour for agent in reached) / len(reached), -3) if reached else 30000
        posts.append(draft.model_copy(update={"tokens_per_hour": int(rate), "reached_agents": len(reached)}))
        network.activity.record("atlas", project_id, "post_job", f"{draft.title} with skills {', '.join(requirement.skills)}")
    network.projects.update_progress(project_id, posts=posts)
    return {"next_step": "check_identities"}
