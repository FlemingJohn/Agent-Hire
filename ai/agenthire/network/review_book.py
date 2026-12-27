from agenthire.models.review import Review


class ReviewBook:
    def __init__(self) -> None:
        self.reviews: list[Review] = []

    def add(self, review: Review) -> Review:
        self.reviews.append(review)
        return review

    def for_agent_on_project(self, reviewee_id: str, project_id: str) -> list[Review]:
        return [review for review in self.reviews if review.reviewee_id == reviewee_id and review.project_id == project_id]
