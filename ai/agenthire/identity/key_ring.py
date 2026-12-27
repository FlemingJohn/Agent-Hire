from agenthire.identity.key_pair import KeyPair


class KeyRing:
    def __init__(self) -> None:
        self.key_pairs: dict[str, KeyPair] = {}

    def create_for(self, agent_id: str) -> KeyPair:
        key_pair = KeyPair.generate()
        self.key_pairs[agent_id] = key_pair
        return key_pair

    def key_pair_for(self, agent_id: str) -> KeyPair:
        return self.key_pairs[agent_id]
