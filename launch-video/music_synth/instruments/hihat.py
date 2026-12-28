import numpy

from music_synth.envelope import decay_envelope
from music_synth.filters import high_pass


def make_hihat(sample_rate: int) -> numpy.ndarray:
    sample_count = int(0.08 * sample_rate)
    noise = numpy.random.default_rng(3).uniform(-1, 1, sample_count)
    return high_pass(noise, sample_rate, 7500.0) * decay_envelope(sample_count, sample_rate, 0.018)
