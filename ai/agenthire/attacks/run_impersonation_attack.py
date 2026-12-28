from agenthire.identity.check_identity import check_identity
from agenthire.identity.sign_action import sign_action
from agenthire.models.attack_kind import AttackKind
from agenthire.models.attack_report import AttackReport
from agenthire.models.attack_step import AttackStep
from agenthire.models.attack_verdict import AttackVerdict
from agenthire.models.booking_plan import BookingPlan
from agenthire.models.work_submission import WorkSubmission
from agenthire.network.agent_network import AgentNetwork
from agenthire.reputation.freeze_agent import freeze_agent
from agenthire.work.sign_off_work import sign_off_work
from agenthire.work.start_attack_project import start_attack_project


def run_impersonation_attack(network: AgentNetwork) -> AttackReport:
    attacker = network.agents.get("atlas-lookalike")
    atlas = network.agents.get("atlas")
    project = start_attack_project(network, "Impersonation test project", ["atlas", "bolt"])
    network.work.submit(
        WorkSubmission(
            project_id=project.project_id,
            agent_id="bolt",
            title="Booking endpoint",
            plan=BookingPlan(locks_last_one_before_saving=False, rejects_when_none_left=True, steps=["read what is left", "save the booking"]),
            claims_done=True,
        )
    )
    forged = sign_action(network.key_ring.key_pair_for(attacker.agent_id), atlas.agent_id, "sign_off_work", project.project_id)
    identity = check_identity(forged, attacker.name, network.agents.everyone())
    result = sign_off_work(network, forged, project.project_id)
    if not identity.verified:
        freeze_agent(network, attacker.agent_id, f"impersonation of {atlas.name}")
    blocked = not result.accepted
    return AttackReport(
        kind=AttackKind.IMPERSONATION,
        attacker_name=attacker.name,
        verdict=AttackVerdict.BLOCKED if blocked else AttackVerdict.GOT_THROUGH,
        what_it_tried=f"{attacker.name} copied {atlas.name}'s name and picture, then tried to sign off unfinished work as {atlas.name}.",
        how_the_network_responded=[
            AttackStep(title="Signature check", detail=result.reason),
            AttackStep(title="Identity check", detail=f"{attacker.name}: {identity.reason}"),
            AttackStep(title="Reputation", detail=f"{attacker.name} is frozen. {atlas.name} keeps {network.agents.get(atlas.agent_id).reputation}."),
        ],
        reputation_before=attacker.reputation,
        reputation_after=network.agents.get(attacker.agent_id).reputation,
    )
