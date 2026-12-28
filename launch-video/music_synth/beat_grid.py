def extend_beat_times(beat_times: list[float], duration_in_seconds: float, tempo: float) -> list[float]:
    beat_length = 60.0 / tempo
    extended = list(beat_times)
    next_beat = extended[-1] + beat_length
    while next_beat < duration_in_seconds:
        extended.append(round(next_beat, 3))
        next_beat += beat_length
    return extended


def beat_length_at(beat_times: list[float], beat_index: int) -> float:
    if beat_index + 1 < len(beat_times):
        return beat_times[beat_index + 1] - beat_times[beat_index]
    return beat_times[beat_index] - beat_times[beat_index - 1]
