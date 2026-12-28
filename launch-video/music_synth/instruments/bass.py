import numpy
from scipy.signal import sawtooth

from music_synth.envelope import attack_release_envelope
from music_synth.filters import low_pass


def make_bass_note(frequency: float, length_in_seconds: float, sample_rate: int) -> numpy.ndarray:
    sample_count = int(length_in_seconds * sample_rate)
    times = numpy.arange(sample_count) / sample_rate
    saw = sawtooth(2 * numpy.pi * frequency * times)
    sub = numpy.sin(2 * numpy.pi * frequency / 2 * times)
    tone = low_pass(0.6 * saw, sample_rate, 520.0) + 0.7 * sub
    return tone * attack_release_envelope(sample_count, sample_rate, 0.006, 0.04)
