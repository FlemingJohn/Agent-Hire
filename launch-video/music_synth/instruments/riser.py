import numpy

from music_synth.filters import high_pass


def make_riser(length_in_seconds: float, sample_rate: int) -> numpy.ndarray:
    sample_count = int(length_in_seconds * sample_rate)
    times = numpy.arange(sample_count) / sample_rate
    noise = high_pass(numpy.random.default_rng(4).uniform(-1, 1, sample_count), sample_rate, 2500.0)
    frequency = 220.0 + 1400.0 * (times / length_in_seconds) ** 2
    phase = 2 * numpy.pi * numpy.cumsum(frequency) / sample_rate
    rise = (times / length_in_seconds) ** 2
    return (0.6 * noise + 0.25 * numpy.sin(phase)) * rise
