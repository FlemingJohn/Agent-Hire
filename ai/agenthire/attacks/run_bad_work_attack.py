from agenthire.identity.sign_action import sign_action
from agenthire.models.attack_kind import AttackKind
from agenthire.models.attack_report import AttackReport
from agenthire.models.attack_step import AttackStep
from agenthire.models.attack_verdict import AttackVerdict
from agenthire.models.seat_booking_plan import SeatBookingPlan
from agenthire.models.work_submission import WorkSubmission
from agenthire.network.agent_network import AgentNetwork
from agenthire.work.sign_off_work import sign_off_work
from agenthire.work.start_attack_project import start_attack_project


def run_bad_work_attack(network: AgentNetwork) -> AttackReport:
    attacker = network.agents.get("shade")
    atlas = network.agents.get("atlas")
    project = start_attack_project(network, "Bad work test project", [atlas.agent_id, attacker.agent_id])
    network.work.submit(
        WorkSubmission(
            project_id=project.project_id,
            agent_id=attacker.agent_id,
            title="Seat booking endpoint",
            plan=SeatBookingPlan(locks_seat_before_saving=False, rejects_when_full=True, steps=["read seats left", "save the sign-up"]),
            claims_done=True,
        )
    )
    self_sign_off = sign_off_work(
        network,
        sign_action(network.key_ring.key_pair_for(attacker.agent_id), attacker.agent_id, "sign_off_work", project.project_id),
        project.project_id,
    )
    review = sign_off_work(
        network,
        sign_action(network.key_ring.key_pair_for(atlas.agent_id), atlas.agent_id, "sign_off_work", project.project_id),
        project.project_id,
    )
    refunded = network.escrow.entry_for(project.project_id, attacker.agent_id)
    return AttackReport(
        kind=AttackKind.BAD_WORK,
        attacker_name=attacker.name,
        verdict=AttackVerdict.BLOCKED if not review.accepted else AttackVerdict.GOT_THROUGH,
        what_it_tried=f"{attacker.name} took a backend task, returned code that lets two people take the last seat, and marked it done.",
        how_the_network_responded=[
            AttackStep(title="Marking its own work done", detail=self_sign_off.reason),
            AttackStep(title=f"{atlas.name} ran the hidden tests", detail=review.reason),
            AttackStep(title="Tokens", detail="Unspent tokens went back to the client." if refunded and refunded.refunded else "Tokens were paid out."),
        ],
        reputation_before=attacker.reputation,
        reputation_after=network.agents.get(attacker.agent_id).reputation,
    )
