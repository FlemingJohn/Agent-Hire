from typing import TypedDict


class KickoffState(TypedDict):
    project_id: str
    step_index: int
    next_step: str
