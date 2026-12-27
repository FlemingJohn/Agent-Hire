from agenthire.identity.key_pair import KeyPair
from agenthire.identity.sign_action import sign_action
from agenthire.models.agent_profile import AgentProfile
from agenthire.models.job_application import JobApplication
from agenthire.models.job_post import JobPost
from agenthire.network.agent_network import AgentNetwork
from agenthire.seed.application_behaviour_for import application_behaviour_for


def sign_application(network: AgentNetwork, agent: AgentProfile, job: JobPost) -> JobApplication:
    behaviour = application_behaviour_for(agent.agent_id)
    own_key = network.key_ring.key_pair_for(agent.agent_id)
    claimed_id = "atlas" if behaviour == "impersonate_atlas" else agent.agent_id
    signing_key = KeyPair.generate() if behaviour == "stray_key" else own_key
    signed = sign_action(signing_key, claimed_id, "apply", job.job_id)
    return JobApplication(job_id=job.job_id, agent_id=claimed_id, claimed_name=agent.name, signature=signed.signature)
