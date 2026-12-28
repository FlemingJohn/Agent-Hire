from agenthire.kickoff.kickoff_plan import kickoff_plan
from agenthire.kickoff.step_prompt import step_prompt
from agenthire.seed.build_seeded_network import build_seeded_network
from tests.hire_rehearsal_team import hire_rehearsal_team
from tests.test_kickoff_graph import run_kickoff


async def finish_a_project(network, project_id: str) -> None:
    await hire_rehearsal_team(network, project_id)
    network.sessions.open(project_id, "Campus event sign-up app", "invite")
    await run_kickoff(network, project_id)


async def test_each_agent_writes_in_its_own_notebook_after_a_project():
    network = build_seeded_network()
    await finish_a_project(network, "n1")
    assert [lesson.text for lesson in network.notebooks.lessons_of("forge")] == ["Lock the shared row before checking what is left, so two requests cannot both win."]
    assert {lesson.agent_id for lesson in network.notebooks.everyones_lessons()} == {"atlas", "nova", "forge"}
    assert network.notebooks.lessons_of("bolt") == []


async def test_an_agent_reads_only_its_own_notebook_on_the_next_project():
    network = build_seeded_network()
    await finish_a_project(network, "n1")
    await hire_rehearsal_team(network, "n2")
    network.sessions.open("n2", "Library room booking", "invite")
    prompt = step_prompt(network, network.projects.get("n2"), kickoff_plan()[1], "forge")
    assert "Lock the shared row" in prompt
    assert "Agree on what done means" not in prompt


async def test_the_same_lesson_is_not_written_twice():
    network = build_seeded_network()
    await finish_a_project(network, "n1")
    await finish_a_project(network, "n2")
    assert len(network.notebooks.lessons_of("forge")) == 1
