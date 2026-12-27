from langchain_core.language_models import BaseChatModel

from agenthire.language_model.build_azure_chat_model import build_azure_chat_model


class AzureModelSource:
    def __init__(self) -> None:
        self.model = build_azure_chat_model()

    def model_for(self, agent_id: str, task_name: str) -> BaseChatModel:
        return self.model
