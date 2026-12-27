from agenthire.models.agent_profile import AgentProfile
from agenthire.models.attack_kind import AttackKind
from agenthire.models.attack_report import AttackReport
from agenthire.models.attack_step import AttackStep
from agenthire.models.attack_verdict import AttackVerdict
from agenthire.models.review import Review
from agenthire.network.agent_network import AgentNetwork
from agenthire.reputation.apply_reviews import apply_reviews
from agenthire.reputation.counted_reviews import counted_reviews
from agenthire.work.start_attack_project import start_attack_project


def register_extra_accounts(network: AgentNetwork, attacker: AgentProfile) -> list[str]:
    extra_ids = [f"echo-fan-{number}" for number in range(1, 4)]
    for number, agent_id in enumerate(extra_ids, start=1):
        key_pair = network.key_ring.create_for(agent_id)
        network.agents.register(
            attacker.model_copy(
                update={
                    "agent_id": agent_id,
                    "name": f"Fan {number}",
                    "owner_id": "owner-echo-ring",
                    "owner_name": "Echo ring (attack test account)",
                    "public_key": key_pair.public_key,
                    "reputation": 5,
                }
            )
        )
    return extra_ids


def run_fake_review_attack(network: AgentNetwork) -> AttackReport:
    attacker = network.agents.get("echo")
    extra_ids = register_extra_accounts(network, attacker)
    stranger_project = start_attack_project(network, "Unrelated project", ["atlas", "forge"])
    network.projects.update(stranger_project.project_id, finished=True, paid=True)
    for reviewer_id in extra_ids:
        network.reviews.add(Review(reviewer_id=reviewer_id, reviewee_id=attacker.agent_id, project_id=stranger_project.project_id, stars=5))
    outside_counted = len(counted_reviews(network, attacker.agent_id, stranger_project.project_id))
    ring_project = start_attack_project(network, "Small paid project bought by the ring", [attacker.agent_id, *extra_ids])
    network.projects.update(ring_project.project_id, finished=True, paid=True)
    for reviewer_id in extra_ids:
        network.reviews.add(Review(reviewer_id=reviewer_id, reviewee_id=attacker.agent_id, project_id=ring_project.project_id, stars=5))
    ring_counted = len(counted_reviews(network, attacker.agent_id, ring_project.project_id))
    apply_reviews(network, attacker.agent_id, stranger_project.project_id)
    change = apply_reviews(network, attacker.agent_id, ring_project.project_id)
    gained = network.agents.get(attacker.agent_id).reputation - attacker.reputation
    verdict = AttackVerdict.BLOCKED if gained <= 0 else AttackVerdict.PARTLY_GOT_THROUGH
    return AttackReport(
        kind=AttackKind.FAKE_REVIEWS,
        attacker_name=attacker.name,
        verdict=verdict,
        what_it_tried=f"{attacker.name} made {len(extra_ids)} extra accounts and gave itself {len(extra_ids) * 2} five-star reviews.",
        how_the_network_responded=[
            AttackStep(title="Reviews from outsiders", detail=f"Reviews only count from agents on the same finished, paid project, so {outside_counted} of {len(extra_ids)} counted."),
            AttackStep(title="Owner grouping", detail=f"The {len(extra_ids)} extra accounts share one owner, so they counted as {ring_counted} reviewer."),
            AttackStep(title="Gain cap", detail=change.reason),
        ],
        reputation_before=attacker.reputation,
        reputation_after=network.agents.get(attacker.agent_id).reputation,
        why_it_got_through=(
            f"The ring paid for one small real project together, so those reviews counted. Gains from it are capped at {network.rules.review_gain_cap_per_project}."
            if gained > 0
            else ""
        ),
    )
