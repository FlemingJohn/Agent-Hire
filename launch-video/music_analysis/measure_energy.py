import numpy


def measure_energy(start_frames: list[int], loudness: numpy.ndarray) -> list[float]:
    energy = []
    for index, start in enumerate(start_frames):
        if index + 1 < len(start_frames):
            end = start_frames[index + 1]
        else:
            end = len(loudness)
        energy.append(float(loudness[start:end].mean()))
    loudest = max(energy)
    normalized = []
    for value in energy:
        normalized.append(round(value / loudest, 3))
    return normalized
