from pydantic import BaseModel


class Section(BaseModel):
    name: str
    first_bar: int
    last_bar: int
    kick: bool
    clap: bool
    hats: bool
    bass: bool
    pad: bool
    lead: bool
    arpeggio: bool
    riser_into_next: bool
    energy: float


class SongPlan(BaseModel):
    sample_rate: int
    duration_in_seconds: float
    beat_times: list[float]
    bar_count: int
    sections: list[Section]
