from livekit.agents.voice.room_io import RoomOptions

from agenthire.voice.voice_assignment import VoiceAssignment


def room_options_for(assignment: VoiceAssignment) -> RoomOptions:
    return RoomOptions(audio_input=assignment.listens_to_client, close_on_disconnect=False)
