from datetime import UTC, datetime
from uuid import uuid4

from langgraph.store.base import BaseStore
from langgraph.store.memory import InMemoryStore

from agenthire.models.agent_lesson import AgentLesson


class PrivateNotebooks:
    def __init__(self, store: BaseStore | None = None) -> None:
        self.store = store or InMemoryStore()

    def write(self, agent_id: str, text: str) -> AgentLesson:
        lesson = AgentLesson(agent_id=agent_id, text=text, learned_at=datetime.now(UTC))
        self.store.put(("notebooks", agent_id), uuid4().hex, lesson.model_dump(mode="json"))
        return lesson

    def lessons_of(self, agent_id: str) -> list[AgentLesson]:
        return self.read(("notebooks", agent_id))

    def everyones_lessons(self) -> list[AgentLesson]:
        return self.read(("notebooks",))

    def read(self, namespace: tuple[str, ...]) -> list[AgentLesson]:
        lessons = [AgentLesson.model_validate(item.value) for item in self.store.search(namespace, limit=1000)]
        return sorted(lessons, key=lambda lesson: lesson.learned_at)
