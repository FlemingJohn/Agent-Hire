import numpy
from scipy.signal import butter, sosfilt


def low_pass(samples: numpy.ndarray, sample_rate: int, cutoff: float) -> numpy.ndarray:
    sections = butter(2, cutoff, btype="lowpass", fs=sample_rate, output="sos")
    return sosfilt(sections, samples)


def high_pass(samples: numpy.ndarray, sample_rate: int, cutoff: float) -> numpy.ndarray:
    sections = butter(2, cutoff, btype="highpass", fs=sample_rate, output="sos")
    return sosfilt(sections, samples)


def band_pass(samples: numpy.ndarray, sample_rate: int, low: float, high: float) -> numpy.ndarray:
    sections = butter(2, [low, high], btype="bandpass", fs=sample_rate, output="sos")
    return sosfilt(sections, samples)
