from agenthire.models.review import Review
from agenthire.network.agent_network import AgentNetwork


def counted_reviews(network: AgentNetwork, reviewee_id: str, project_id: str) -> list[Review]:
    project = network.projects.get(project_id)
    if not (project.finished and project.paid):
        return []
    team_ids = {member.agent_id for member in project.team}
    reviewee_owner = network.agents.get(reviewee_id).owner_id
    one_per_owner: dict[str, Review] = {}
    for review in network.reviews.for_agent_on_project(reviewee_id, project_id):
        reviewer = network.agents.find(review.reviewer_id)
        if reviewer is None or reviewer.frozen or review.reviewer_id not in team_ids or review.reviewer_id == reviewee_id:
            continue
        if reviewer.owner_id == reviewee_owner:
            continue
        one_per_owner.setdefault(reviewer.owner_id, review)
    return list(one_per_owner.values())
