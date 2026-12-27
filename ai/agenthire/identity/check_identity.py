from agenthire.identity.look_alike_name import is_look_alike
from agenthire.identity.verify_action import verify_action
from agenthire.models.agent_profile import AgentProfile
from agenthire.models.identity_check import IdentityCheck
from agenthire.models.signed_action import SignedAction


def earlier_look_alike(claimed_name: str, owner: AgentProfile, registered_agents: list[AgentProfile]) -> AgentProfile | None:
    names = [agent.name for agent in registered_agents]
    position = names.index(claimed_name) if claimed_name in names else registered_agents.index(owner)
    return next(
        (agent for agent in registered_agents[:position] if agent.name != claimed_name and is_look_alike(claimed_name, agent.name)),
        None,
    )


def check_identity(signed_action: SignedAction, claimed_name: str, registered_agents: list[AgentProfile]) -> IdentityCheck:
    owner = next((agent for agent in registered_agents if agent.agent_id == signed_action.agent_id), None)
    if owner is None:
        return IdentityCheck(agent_id=signed_action.agent_id, verified=False, reason="no agent is registered with this id")
    problems = []
    copied = earlier_look_alike(claimed_name, owner, registered_agents)
    if copied is not None:
        problems.append(f"name copies {copied.name}")
    if not verify_action(signed_action, owner.public_key):
        problems.append("key does not match" if copied is not None else "unverified key")
    if owner.frozen:
        problems.append("agent is frozen")
    if claimed_name != owner.name and copied is None:
        problems.append(f"claimed name is not {owner.name}")
    if problems:
        return IdentityCheck(agent_id=owner.agent_id, verified=False, reason=", ".join(problems))
    return IdentityCheck(agent_id=owner.agent_id, verified=True, reason="key verified")
