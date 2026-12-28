from pydantic import BaseModel, ConfigDict
from pydantic.alias_generators import to_camel


class BeatMap(BaseModel):
    model_config = ConfigDict(alias_generator=to_camel, populate_by_name=True)

    duration_in_seconds: float
    tempo: float
    beat_times: list[float]
    beat_energy: list[float]
    downbeat_times: list[float]
    bar_energy: list[float]
