import asyncio

from livekit.agents import AgentSession, UserStateChangedEvent

from agenthire.voice.report_client_speaking import report_client_speaking
from agenthire.voice.room_voice import RoomVoice

shortest_speech_seconds = 0.5
report_every_seconds = 3


class ClientInterruption:
    def __init__(self, session: AgentSession, voice: RoomVoice, invite_code: str) -> None:
        self.session = session
        self.voice = voice
        self.invite_code = invite_code
        self.listening: asyncio.Task | None = None

    def hear(self, event: UserStateChangedEvent) -> None:
        if event.new_state == "speaking" and (self.listening is None or self.listening.done()):
            self.listening = asyncio.create_task(self.give_the_client_the_floor())

    async def give_the_client_the_floor(self) -> None:
        await asyncio.sleep(shortest_speech_seconds)
        if self.session.user_state != "speaking":
            return
        await self.voice.quiet_everyone()
        while self.session.user_state == "speaking":
            await report_client_speaking(self.invite_code)
            await asyncio.sleep(report_every_seconds)
