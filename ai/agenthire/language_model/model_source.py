from typing import Protocol

from langchain_core.language_models import BaseChatModel


class ModelSource(Protocol):
    def model_for(self, agent_id: str, task_name: str) -> BaseChatModel: ...
