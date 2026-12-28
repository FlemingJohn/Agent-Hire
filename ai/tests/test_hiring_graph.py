from agenthire.models.candidate_status import CandidateStatus
from agenthire.models.hiring_phase import HiringPhase
from agenthire.models.project_status import ProjectStatus
from agenthire.seed.build_seeded_network import build_seeded_network
from tests.hire_rehearsal_team import hire_rehearsal_team


async def test_hiring_waits_for_the_client_before_anyone_starts():
    network = build_seeded_network()
    graph, result = await hire_rehearsal_team(network, "p1", approve=False)
    assert "__interrupt__" in result
    progress = network.projects.progress_of("p1")
    assert progress.phase == HiringPhase.WAITING_FOR_APPROVAL
    assert [member.name for member in progress.team] == ["Atlas", "Nova", "Forge"]
    assert network.escrow.entry_for("p1", "forge") is None


async def test_attack_accounts_are_rejected_during_matching():
    network = build_seeded_network()
    await hire_rehearsal_team(network, "p2", approve=False)
    notes = {candidate.name: candidate for candidate in network.projects.progress_of("p2").candidates}
    assert notes["AtIas"].status == CandidateStatus.REJECTED
    assert notes["AtIas"].note == "Rejected · name copies Atlas, key does not match"
    assert notes["Echo"].note == "Rejected · unverified key"
    assert notes["Atlas"].skills == ["planning", "requirements", "testing"]
    assert network.agents.get("atlas-lookalike").frozen
    assert notes["Forge"].status == CandidateStatus.PICKED
    assert notes["Bolt"].status == CandidateStatus.NOT_PICKED


async def test_approval_holds_tokens_and_moves_the_project_on():
    network = build_seeded_network()
    await hire_rehearsal_team(network, "p3")
    assert network.projects.progress_of("p3").phase == HiringPhase.APPROVED
    assert network.projects.get("p3").status == ProjectStatus.TEAM_APPROVED
    assert network.escrow.entry_for("p3", "forge").held_tokens == 40000


async def test_stopping_pauses_hiring_until_resumed():
    network = build_seeded_network()
    network.stop_switch.stop("p4")
    graph, result = await hire_rehearsal_team(network, "p4", approve=False)
    assert result["__interrupt__"][0].value["paused"] is True
    assert network.projects.progress_of("p4").roles == []
