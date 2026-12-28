import asyncio

from livekit.agents import Agent, ConversationItemAddedEvent, StopResponse, llm

from agenthire.voice.report_client_words import report_client_words


class ClientListener(Agent):
    def __init__(self, instructions: str, invite_code: str) -> None:
        super().__init__(instructions=instructions)
        self.invite_code = invite_code
        self.reports: set[asyncio.Task] = set()

    async def on_user_turn_completed(self, turn_ctx: llm.ChatContext, new_message: llm.ChatMessage) -> None:
        self.pass_on(new_message)
        raise StopResponse()

    def hear_while_speaking(self, event: ConversationItemAddedEvent) -> None:
        if isinstance(event.item, llm.ChatMessage) and event.item.role == "user":
            self.pass_on(event.item)

    def pass_on(self, message: llm.ChatMessage) -> None:
        words = (message.text_content or "").strip()
        if not words:
            return
        report = asyncio.create_task(report_client_words(self.invite_code, words[:500]))
        self.reports.add(report)
        report.add_done_callback(self.reports.discard)
