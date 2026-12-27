import asyncio

from langchain_core.language_models.fake_chat_models import GenericFakeChatModel


class ScriptedChatModel(GenericFakeChatModel):
    pause_seconds: float = 0

    def bind_tools(self, tools, **kwargs):
        return self

    async def _agenerate(self, messages, stop=None, run_manager=None, **kwargs):
        await asyncio.sleep(self.pause_seconds)
        return await super()._agenerate(messages, stop=stop, run_manager=run_manager, **kwargs)
