from livekit import api

from agenthire.voice.room_name_for import room_name_for


async def create_session_room(project_id: str) -> str:
    name = room_name_for(project_id)
    async with api.LiveKitAPI() as livekit:
        await livekit.room.create_room(api.CreateRoomRequest(name=name, empty_timeout=600, departure_timeout=120, max_participants=12))
    return name
