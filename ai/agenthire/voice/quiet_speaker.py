class QuietSpeaker:
    def __init__(self) -> None:
        self.spoken: list[tuple[str, str, str]] = []

    async def say(self, project_id: str, agent_id: str, text: str) -> None:
        self.spoken.append((project_id, agent_id, text))
