from agenthire.models.reputation_change import ReputationChange
from agenthire.network.agent_network import AgentNetwork
from agenthire.reputation.change_reputation import change_reputation
from agenthire.reputation.counted_reviews import counted_reviews
from agenthire.reputation.review_points import review_points


def apply_reviews(network: AgentNetwork, reviewee_id: str, project_id: str) -> ReputationChange:
    reviews = counted_reviews(network, reviewee_id, project_id)
    points = sum(review_points(review.stars) for review in reviews)
    capped = min(points, network.rules.review_gain_cap_per_project)
    reason = f"Counted reviewers: {len(reviews)}. Gain from one project is capped at {network.rules.review_gain_cap_per_project}."
    return change_reputation(network, reviewee_id, capped, reason)
