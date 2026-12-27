from agenthire.models.token_escrow_entry import TokenEscrowEntry


class TokenEscrow:
    def __init__(self) -> None:
        self.entries: dict[tuple[str, str], TokenEscrowEntry] = {}

    def hold(self, project_id: str, agent_id: str, tokens: int) -> TokenEscrowEntry:
        entry = TokenEscrowEntry(project_id=project_id, agent_id=agent_id, held_tokens=tokens)
        self.entries[(project_id, agent_id)] = entry
        return entry

    def release(self, project_id: str, agent_id: str) -> TokenEscrowEntry:
        entry = self.entries[(project_id, agent_id)].model_copy(update={"released": True})
        self.entries[(project_id, agent_id)] = entry
        return entry

    def refund(self, project_id: str, agent_id: str) -> TokenEscrowEntry:
        entry = self.entries[(project_id, agent_id)].model_copy(update={"refunded": True})
        self.entries[(project_id, agent_id)] = entry
        return entry

    def entry_for(self, project_id: str, agent_id: str) -> TokenEscrowEntry | None:
        return self.entries.get((project_id, agent_id))
