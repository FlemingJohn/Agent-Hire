from livekit import rtc
from livekit.agents.voice.room_io import RoomIO


class ReturningClient:
    def __init__(self, room: rtc.Room, room_io: RoomIO) -> None:
        self.room = room
        self.room_io = room_io

    def listen_again(self, _: rtc.RemoteParticipant) -> None:
        if self.room_io.linked_participant is not None:
            return
        people = [person for person in self.room.remote_participants.values() if person.kind == rtc.ParticipantKind.PARTICIPANT_KIND_STANDARD]
        if people:
            self.room_io.set_participant(people[-1].identity)
