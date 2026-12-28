from livekit import api

from agenthire.voice.room_name_for import room_name_for


async def ready_voice_agents(project_id: str) -> set[str]:
    async with api.LiveKitAPI() as livekit:
        listing = await livekit.room.list_participants(api.ListParticipantsRequest(room=room_name_for(project_id)))
    return {participant.attributes.get("agent_id", "") for participant in listing.participants if participant.attributes.get("ready") == "yes"}
