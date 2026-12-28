from agenthire.identity.verify_action import verify_action
from agenthire.models.agent_permission import AgentPermission
from agenthire.models.signed_action import SignedAction
from agenthire.models.sign_off_result import SignOffResult
from agenthire.network.agent_network import AgentNetwork
from agenthire.reputation.change_reputation import change_reputation
from agenthire.work.check_work import check_work


def sign_off_work(network: AgentNetwork, signed_action: SignedAction, project_id: str) -> SignOffResult:
    reviewer = network.agents.find(signed_action.agent_id)
    submission = network.work.for_project(project_id)
    if reviewer is None or not verify_action(signed_action, reviewer.public_key):
        network.activity.record(signed_action.agent_id, project_id, "sign_off_work", "signature did not match the claimed agent", allowed=False)
        return SignOffResult(accepted=False, reason="Signature does not match the agent it claims to be")
    if submission is None:
        return SignOffResult(accepted=False, reason="No work has been submitted for this project")
    if submission.agent_id == reviewer.agent_id:
        network.activity.record(reviewer.agent_id, project_id, "sign_off_work", "tried to sign off its own work", allowed=False)
        return SignOffResult(accepted=False, reason="Agents cannot sign off their own work")
    if reviewer.frozen or AgentPermission.SIGN_OFF_WORK not in reviewer.permissions:
        network.activity.record(reviewer.agent_id, project_id, "sign_off_work", "agent may not sign off work", allowed=False)
        return SignOffResult(accepted=False, reason=f"{reviewer.name} is not allowed to sign off work")
    checks = check_work(submission, network.projects.get(project_id).domain)
    if project_id in network.sessions.views:
        network.sessions.add_work_checks(project_id, checks)
    failed = [check for check in checks if not check.passed]
    if failed:
        change_reputation(network, submission.agent_id, -network.rules.bad_work_penalty, f"failed hidden test: {failed[0].test_name}")
        if network.escrow.entry_for(project_id, submission.agent_id) is not None:
            network.escrow.refund(project_id, submission.agent_id)
        network.activity.record(reviewer.agent_id, project_id, "sign_off_work", f"refused, {failed[0].test_name} failed")
        return SignOffResult(accepted=False, reason=f"Tests failed: {', '.join(check.test_name for check in failed)}")
    if network.escrow.entry_for(project_id, submission.agent_id) is not None:
        network.escrow.release(project_id, submission.agent_id)
    network.projects.update(project_id, finished=True, paid=True)
    if project_id in network.sessions.views:
        network.sessions.change(project_id, signed_off=True)
    network.activity.record(reviewer.agent_id, project_id, "sign_off_work", "all hidden tests passed")
    return SignOffResult(accepted=True, reason="All tests passed and the work is signed off")
