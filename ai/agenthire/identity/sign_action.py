from agenthire.identity.key_pair import KeyPair
from agenthire.models.signed_action import SignedAction


def sign_action(key_pair: KeyPair, agent_id: str, action: str, payload: str) -> SignedAction:
    unsigned = SignedAction(agent_id=agent_id, action=action, payload=payload, signature="")
    signature = key_pair.private_key.sign(unsigned.signed_text())
    return unsigned.model_copy(update={"signature": signature.hex()})
