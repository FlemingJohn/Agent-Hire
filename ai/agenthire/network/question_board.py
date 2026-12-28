from collections import defaultdict

from agenthire.models.business_question import BusinessQuestion


class QuestionBoard:
    def __init__(self) -> None:
        self.prepared: dict[str, list[BusinessQuestion]] = defaultdict(list)
        self.asked: dict[str, list[str]] = defaultdict(list)
        self.last_cut_in_step: dict[str, int] = {}

    def prepare(self, project_id: str, questions: list[BusinessQuestion]) -> None:
        self.prepared[project_id] = list(questions)

    def ask(self, project_id: str, question: BusinessQuestion, step_index: int) -> None:
        self.prepared[project_id] = [kept for kept in self.prepared[project_id] if kept.question != question.question]
        self.asked[project_id].append(question.question)
        self.last_cut_in_step[project_id] = step_index
