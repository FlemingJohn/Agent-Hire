import librosa
import numpy


def find_beats(samples: numpy.ndarray, sample_rate: int) -> tuple[float, numpy.ndarray]:
    tempo, beat_frames = librosa.beat.beat_track(y=samples, sr=sample_rate)
    return float(numpy.atleast_1d(tempo)[0]), beat_frames
