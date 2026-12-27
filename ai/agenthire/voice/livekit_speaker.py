import asyncio

from livekit import api

from agenthire.voice.room_name_for import room_name_for
from agenthire.voice.speech_message import SpeechMessage


class LiveKitSpeaker:
    async def say(self, project_id: str, agent_id: str, text: str) -> None:
        message = SpeechMessage(agent_id=agent_id, text=text)
        async with api.LiveKitAPI() as livekit:
            await livekit.room.send_data(
                api.SendDataRequest(
                    room=room_name_for(project_id),
                    data=message.model_dump_json().encode(),
                    kind=api.DataPacket.Kind.RELIABLE,
                    topic="agent-speech",
                )
            )
        await asyncio.sleep(len(text.split()) / 2.6 + 0.8)
