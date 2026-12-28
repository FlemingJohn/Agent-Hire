from agenthire.kickoff.kickoff_step import KickoffStep
from agenthire.kickoff.prompt_folder_for import prompt_folder_for
from agenthire.network.agent_network import AgentNetwork
from agenthire.prompts.load_prompt import load_prompt
from agenthire.seed.persona_for import persona_for


def step_prompt(network: AgentNetwork, step: KickoffStep, agent_id: str) -> str:
    speaker = network.agents.get(agent_id)
    meeting = load_prompt("meeting", "kickoff", agent_name=speaker.name, role_title=speaker.role.value.replace("_", " "), persona=persona_for(agent_id))
    return f"{meeting}\n{load_prompt(prompt_folder_for(step.role), step.prompt_name)}"
