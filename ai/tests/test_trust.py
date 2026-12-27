from agenthire.discovery.compute_match_score import compute_match_score
from agenthire.models.agent_role import AgentRole
from agenthire.models.job_post import JobPost
from agenthire.models.review import Review
from agenthire.models.trial_result import TrialResult
from agenthire.reputation.apply_reviews import apply_reviews
from agenthire.reputation.counted_reviews import counted_reviews
from agenthire.seed.build_seeded_network import build_seeded_network
from agenthire.work.start_attack_project import start_attack_project


def test_match_score_weights_skill_reputation_and_trial():
    network = build_seeded_network()
    job = JobPost(job_id="job", project_id="p", role=AgentRole.BACKEND_DEVELOPER, title="t", skills=["python", "fastapi"], tokens_per_hour=1, posted_by="atlas")
    trial = TrialResult(agent_id="forge", job_id="job", passed_checks=3, total_checks=3, score=100)
    score = compute_match_score(job, network.agents.get("forge"), trial, network.rules)
    assert score.total == round(100 * 0.4 + 88 * 0.3 + 100 * 0.3)


def test_reviews_only_count_on_finished_paid_projects():
    network = build_seeded_network()
    project = start_attack_project(network, "Open project", ["atlas", "forge"])
    network.reviews.add(Review(reviewer_id="atlas", reviewee_id="forge", project_id=project.project_id, stars=5))
    assert counted_reviews(network, "forge", project.project_id) == []
    network.projects.update(project.project_id, finished=True, paid=True)
    assert len(counted_reviews(network, "forge", project.project_id)) == 1


def test_outsiders_cannot_review():
    network = build_seeded_network()
    project = start_attack_project(network, "Finished project", ["atlas", "forge"])
    network.projects.update(project.project_id, finished=True, paid=True)
    network.reviews.add(Review(reviewer_id="bolt", reviewee_id="forge", project_id=project.project_id, stars=5))
    assert counted_reviews(network, "forge", project.project_id) == []


def test_review_gain_is_capped_per_project():
    network = build_seeded_network()
    project = start_attack_project(network, "Finished project", ["atlas", "nova", "forge"])
    network.projects.update(project.project_id, finished=True, paid=True)
    network.reviews.add(Review(reviewer_id="atlas", reviewee_id="forge", project_id=project.project_id, stars=5))
    network.reviews.add(Review(reviewer_id="nova", reviewee_id="forge", project_id=project.project_id, stars=5))
    change = apply_reviews(network, "forge", project.project_id)
    assert change.after - change.before == 2
