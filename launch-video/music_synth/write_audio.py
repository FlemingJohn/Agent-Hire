import numpy
import soundfile


def write_audio(samples: numpy.ndarray, path: str, sample_rate: int) -> None:
    soundfile.write(path, samples, sample_rate)
