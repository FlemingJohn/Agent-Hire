import numpy


def place_sound(track: numpy.ndarray, sound: numpy.ndarray, start_second: float, gain: float, sample_rate: int) -> None:
    start = int(start_second * sample_rate)
    if start >= len(track):
        return
    end = min(len(track), start + len(sound))
    track[start:end] += gain * sound[: end - start]
