from types import SimpleNamespace

from livekit import rtc

from agenthire.voice.returning_client import ReturningClient


def person(identity: str, kind=rtc.ParticipantKind.PARTICIPANT_KIND_STANDARD) -> SimpleNamespace:
    return SimpleNamespace(identity=identity, kind=kind)


def test_atlas_listens_to_the_client_who_comes_back():
    heard = []
    room_io = SimpleNamespace(linked_participant=person("person-1"), set_participant=heard.append)
    agent = person("agent-nova", rtc.ParticipantKind.PARTICIPANT_KIND_AGENT)
    room = SimpleNamespace(remote_participants={"person-2": person("person-2"), "agent-nova": agent})
    returning = ReturningClient(room, room_io)
    returning.listen_again(room.remote_participants["person-2"])
    assert heard == []
    room_io.linked_participant = None
    returning.listen_again(agent)
    assert heard == ["person-2"]
    room.remote_participants = {"agent-nova": agent}
    returning.listen_again(agent)
    assert heard == ["person-2"]
