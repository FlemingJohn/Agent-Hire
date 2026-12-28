import asyncio

import pytest
from livekit.agents import ConversationItemAddedEvent, StopResponse, llm

from agenthire.voice import client_listener
from agenthire.voice.client_listener import ClientListener


@pytest.fixture
def reported(monkeypatch):
    kept = []

    async def keep_words(invite_code: str, text: str) -> None:
        kept.append((invite_code, text))

    monkeypatch.setattr(client_listener, "report_client_words", keep_words)
    return kept


async def test_a_finished_client_turn_is_reported_once(reported):
    listener = ClientListener("You are Atlas.", "invite")
    for words in ["What database are we using?", "  "]:
        with pytest.raises(StopResponse):
            await listener.on_user_turn_completed(llm.ChatContext(), llm.ChatMessage(role="user", content=[words]))
    await asyncio.gather(*listener.reports)
    assert reported == [("invite", "What database are we using?")]


async def test_words_spoken_over_atlas_are_kept_but_its_own_lines_are_not(reported):
    listener = ClientListener("You are Atlas.", "invite")
    for role, words in [("assistant", "Welcome, everyone."), ("user", "Who signs off the work?")]:
        listener.hear_while_speaking(ConversationItemAddedEvent(item=llm.ChatMessage(role=role, content=[words])))
    await asyncio.gather(*listener.reports)
    assert reported == [("invite", "Who signs off the work?")]
