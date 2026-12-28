import asyncio

from livekit import rtc
from livekit.agents import AgentSession, AgentStateChangedEvent

from agenthire.voice.speaking_notice import SpeakingNotice
from agenthire.voice.speech_message import SpeechMessage

voice_making_seconds = 1.0
longest_wait_seconds = 10


class RoomVoice:
    def __init__(self, room: rtc.Room, session: AgentSession, agent_id: str) -> None:
        self.room = room
        self.session = session
        self.agent_id = agent_id
        self.cutting_off = ""
        self.started: dict[str, asyncio.Event] = {}
        self.next_line: asyncio.Task | None = None
        self.tasks: set[asyncio.Task] = set()

    def hear_packet(self, packet: rtc.DataPacket) -> None:
        if packet.topic == "agent-speech":
            message = SpeechMessage.model_validate_json(packet.data)
            if message.agent_id == self.agent_id:
                if message.cuts_off:
                    self.started[message.cuts_off] = asyncio.Event()
                self.next_line = self.keep(self.speak(message))
        if packet.topic == "client-speaking":
            self.go_quiet()
        if packet.topic == "agent-speaking":
            notice = SpeakingNotice.model_validate_json(packet.data)
            if notice.agent_id in self.started:
                self.started[notice.agent_id].set()
            if notice.cuts_off == self.agent_id:
                self.session.interrupt(force=True)

    async def speak(self, message: SpeechMessage) -> None:
        if message.cuts_off:
            try:
                await asyncio.wait_for(self.started[message.cuts_off].wait(), longest_wait_seconds)
                await asyncio.sleep(max(0, message.cut_after_seconds - voice_making_seconds))
            except TimeoutError:
                pass
        self.cutting_off = message.cuts_off
        self.session.say(message.text, allow_interruptions=False)

    def tell_the_room(self, event: AgentStateChangedEvent) -> None:
        if event.new_state != "speaking":
            return
        notice = SpeakingNotice(agent_id=self.agent_id, cuts_off=self.cutting_off)
        self.cutting_off = ""
        self.keep(self.room.local_participant.publish_data(notice.model_dump_json(), topic="agent-speaking"))

    def go_quiet(self) -> None:
        if self.next_line:
            self.next_line.cancel()
        self.session.interrupt(force=True)

    async def quiet_everyone(self) -> None:
        self.go_quiet()
        await self.room.local_participant.publish_data("client", topic="client-speaking")

    def keep(self, work) -> asyncio.Task:
        task = asyncio.create_task(work)
        self.tasks.add(task)
        task.add_done_callback(self.tasks.discard)
        return task
