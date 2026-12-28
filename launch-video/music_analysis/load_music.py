import librosa
import numpy


def load_music(path: str) -> tuple[numpy.ndarray, int]:
    samples, sample_rate = librosa.load(path, sr=22050, mono=True)
    return samples, sample_rate
