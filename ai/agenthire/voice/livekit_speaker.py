import asyncio
from collections import defaultdict
from collections.abc import Callable

from livekit import api

from agenthire.voice.client_floor import ClientFloor
from agenthire.voice.room_name_for import room_name_for
from agenthire.voice.speaking_time import heard_seconds, speaking_seconds
from agenthire.voice.speech_message import SpeechMessage
from agenthire.voice.spoken_line import SpokenLine

voice_start_seconds = 1.7


class LiveKitSpeaker:
    def __init__(self) -> None:
        self.floors: dict[str, asyncio.Lock] = defaultdict(asyncio.Lock)
        self.client_floor = ClientFloor()

    async def say(self, project_id: str, agent_id: str, text: str) -> None:
        while True:
            await self.client_floor.wait_until_free(project_id)
            async with self.floors[project_id]:
                if self.client_floor.is_taken(project_id):
                    continue
                self.client_floor.talking[project_id] = agent_id
                await self.send(project_id, SpeechMessage(agent_id=agent_id, text=text))
                await self.client_floor.sleep_unless_taken(project_id, speaking_seconds(text))
                self.client_floor.talking.pop(project_id, None)
                return

    async def answer(self, project_id: str, agent_id: str, text: str) -> None:
        async with self.floors[project_id]:
            await self.send(project_id, SpeechMessage(agent_id=agent_id, text=text))
            await asyncio.sleep(speaking_seconds(text))

    async def say_until_cut_off(self, project_id: str, line: SpokenLine, heard: str, cut_in: SpokenLine, on_cut: Callable[[], None]) -> None:
        async with self.floors[project_id]:
            self.client_floor.talking[project_id] = line.agent_id
            question = SpeechMessage(agent_id=cut_in.agent_id, text=cut_in.text, cuts_off=line.agent_id, cut_after_seconds=heard_seconds(heard))
            await self.send(project_id, question, SpeechMessage(agent_id=line.agent_id, text=line.text))
            client_talks = await self.client_floor.sleep_unless_taken(project_id, voice_start_seconds + heard_seconds(heard))
            if not client_talks:
                self.client_floor.talking[project_id] = cut_in.agent_id
                on_cut()
                await self.client_floor.sleep_unless_taken(project_id, speaking_seconds(cut_in.text))
            self.client_floor.talking.pop(project_id, None)
        if client_talks:
            await self.client_floor.wait_until_free(project_id)
            on_cut()
            await self.say(project_id, cut_in.agent_id, cut_in.text)

    async def send(self, project_id: str, *messages: SpeechMessage) -> None:
        async with api.LiveKitAPI() as livekit:
            for message in messages:
                await livekit.room.send_data(
                    api.SendDataRequest(
                        room=room_name_for(project_id),
                        data=message.model_dump_json().encode(),
                        kind=api.DataPacket.Kind.RELIABLE,
                        topic="agent-speech",
                    )
                )
