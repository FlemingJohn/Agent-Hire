import numpy

from music_synth.envelope import decay_envelope
from music_synth.filters import low_pass


def make_impact(sample_rate: int) -> numpy.ndarray:
    sample_count = int(1.8 * sample_rate)
    times = numpy.arange(sample_count) / sample_rate
    boom = numpy.sin(2 * numpy.pi * 48.0 * times) * decay_envelope(sample_count, sample_rate, 0.5)
    noise = numpy.random.default_rng(5).uniform(-1, 1, sample_count)
    wash = low_pass(noise, sample_rate, 5000.0) * decay_envelope(sample_count, sample_rate, 0.6)
    return 0.8 * boom + 0.35 * wash
