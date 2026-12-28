import numpy


def find_downbeat_phase(beat_frames: numpy.ndarray, onset_strength: numpy.ndarray) -> int:
    best_phase = 0
    best_strength = -1.0
    for phase in range(4):
        strength = 0.0
        for frame in beat_frames[phase::4]:
            strength += float(onset_strength[frame])
        if strength > best_strength:
            best_strength = strength
            best_phase = phase
    return best_phase
