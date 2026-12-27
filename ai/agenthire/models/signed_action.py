from pydantic import BaseModel


class SignedAction(BaseModel):
    agent_id: str
    action: str
    payload: str
    signature: str

    def signed_text(self) -> bytes:
        return f"{self.agent_id}|{self.action}|{self.payload}".encode()
