from importlib.resources import files

import pytest

from agenthire.models.agent_role import AgentRole
from agenthire.trials.trial_task_for import trial_task_for

example_words = {"event", "events", "campus", "student", "students", "seat", "seats", "sign-up", "sign-ups", "signup", "patient", "patients", "clinic", "doctor", "slot", "slots", "tool library", "library"}
prompt_files = [prompt for folder in files("agenthire.prompts").iterdir() if folder.is_dir() for prompt in folder.iterdir() if prompt.name.endswith(".md")]


def words_in(text: str) -> set[str]:
    return {word.strip(".,:;?!\"'(){}").casefold() for word in text.split()}


@pytest.mark.parametrize("prompt", prompt_files, ids=lambda prompt: f"{prompt.parent.name}/{prompt.name}")
def test_every_prompt_has_a_role_responsibilities_and_rules(prompt):
    headings = [line for line in prompt.read_text().splitlines() if line.startswith("#")]
    assert headings == ["# Role", "# Responsibilities", "# Rules"]


@pytest.mark.parametrize("prompt", prompt_files, ids=lambda prompt: f"{prompt.parent.name}/{prompt.name}")
def test_no_prompt_uses_words_from_an_example_business(prompt):
    assert not words_in(prompt.read_text()) & example_words


@pytest.mark.parametrize("role", list(AgentRole))
def test_no_trial_uses_words_from_an_example_business(role):
    task = trial_task_for(role)
    assert not words_in(" ".join([task.title, *(question.text for question in task.questions)])) & example_words
