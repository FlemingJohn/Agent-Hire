import asyncio
from types import SimpleNamespace

from agenthire.voice import client_interruption, livekit_speaker
from agenthire.voice.client_interruption import ClientInterruption
from agenthire.voice.livekit_speaker import LiveKitSpeaker
from agenthire.voice.room_voice import RoomVoice
from agenthire.voice.spoken_line import SpokenLine
from tests.test_room_voice import FakeSession


def recording_speaker(monkeypatch, seconds: float) -> tuple[LiveKitSpeaker, list[str]]:
    speaker, sent = LiveKitSpeaker(), []

    async def keep(project_id: str, *messages) -> None:
        sent.extend(message.text for message in messages)

    monkeypatch.setattr(speaker, "send", keep)
    monkeypatch.setattr(livekit_speaker, "speaking_seconds", lambda text: seconds)
    monkeypatch.setattr(livekit_speaker, "heard_seconds", lambda text: seconds)
    monkeypatch.setattr(livekit_speaker, "voice_start_seconds", 0)
    return speaker, sent


async def test_the_next_line_waits_until_the_client_is_answered(monkeypatch):
    speaker, sent = recording_speaker(monkeypatch, 5)
    line = asyncio.create_task(speaker.say("p1", "nova", "The page shows free slots."))
    await asyncio.sleep(0.05)
    speaker.client_floor.take("p1", 5)
    await asyncio.wait_for(line, 1)
    assert speaker.client_floor.cut_off["p1"] == "nova"
    following = asyncio.create_task(speaker.say("p1", "forge", "I lock the slot."))
    monkeypatch.setattr(livekit_speaker, "speaking_seconds", lambda text: 0)
    await speaker.answer("p1", "atlas", "Yes, they can.")
    assert sent == ["The page shows free slots.", "Yes, they can."]
    speaker.client_floor.give_back("p1")
    await asyncio.wait_for(following, 1)
    assert sent[-1] == "I lock the slot."


async def test_a_question_the_client_talked_over_is_asked_afterwards(monkeypatch):
    speaker, sent = recording_speaker(monkeypatch, 0.3)
    shown = []
    cut_in = SpokenLine(agent_id="atlas", text="Wait, Nova.")
    talk = asyncio.create_task(speaker.say_until_cut_off("p1", SpokenLine(agent_id="nova", text="A long line."), "A long", cut_in, lambda: shown.append("asked")))
    await asyncio.sleep(0.05)
    speaker.client_floor.take("p1", 0.4)
    await asyncio.sleep(0.2)
    assert shown == []
    await asyncio.wait_for(talk, 2)
    assert shown == ["asked"] and sent == ["Wait, Nova.", "A long line.", "Wait, Nova."]


async def test_everyone_goes_quiet_only_when_the_client_really_talks(monkeypatch):
    monkeypatch.setattr(client_interruption, "shortest_speech_seconds", 0.02)
    reports, sent = [], []

    async def report(invite_code: str) -> None:
        reports.append(invite_code)

    async def publish_data(data: str, topic: str) -> None:
        sent.append(topic)

    monkeypatch.setattr(client_interruption, "report_client_speaking", report)
    monkeypatch.setattr(client_interruption, "report_every_seconds", 0.02)
    session = FakeSession()
    session.user_state = "listening"
    voice = RoomVoice(SimpleNamespace(local_participant=SimpleNamespace(publish_data=publish_data)), session, "atlas")
    interruption = ClientInterruption(session, voice, "invite")
    interruption.hear(SimpleNamespace(new_state="speaking"))
    await interruption.listening
    assert session.events == [] and reports == []
    session.user_state = "speaking"
    interruption.hear(SimpleNamespace(new_state="speaking"))
    await asyncio.sleep(0.05)
    session.user_state = "listening"
    await interruption.listening
    assert session.events == ["stopped"] and sent == ["client-speaking"] and set(reports) == {"invite"}


async def test_an_agent_told_the_client_is_talking_stops():
    voice = RoomVoice(SimpleNamespace(), FakeSession(), "nova")
    voice.hear_packet(SimpleNamespace(topic="client-speaking", data=b"client"))
    assert voice.session.events == ["stopped"]
