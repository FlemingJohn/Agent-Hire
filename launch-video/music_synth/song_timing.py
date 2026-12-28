from music_synth.beat_grid import beat_length_at
from music_synth.song_plan import Section, SongPlan


def bar_start(plan: SongPlan, bar: int) -> float:
    return plan.beat_times[bar * 4]


def bar_length(plan: SongPlan, bar: int) -> float:
    if bar * 4 + 4 < len(plan.beat_times):
        return plan.beat_times[bar * 4 + 4] - plan.beat_times[bar * 4]
    return plan.duration_in_seconds - plan.beat_times[bar * 4]


def eighth_times(plan: SongPlan, bar: int) -> list[float]:
    times = []
    for beat in range(4):
        beat_index = bar * 4 + beat
        if beat_index >= len(plan.beat_times):
            break
        beat_time = plan.beat_times[beat_index]
        half_beat = beat_length_at(plan.beat_times, beat_index) / 2
        times.append(beat_time)
        times.append(beat_time + half_beat)
    return times


def section_for_bar(plan: SongPlan, bar: int) -> Section:
    for section in plan.sections:
        if section.first_bar <= bar <= section.last_bar:
            return section
    return plan.sections[-1]


def bar_energy(plan: SongPlan, bar: int) -> float:
    section = section_for_bar(plan, bar)
    if not section.name.endswith("build"):
        return section.energy
    bar_count = section.last_bar - section.first_bar + 1
    progress = (bar - section.first_bar) / max(1, bar_count - 1)
    return section.energy * (0.7 + 0.45 * progress)
