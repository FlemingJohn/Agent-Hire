import numpy

from music_synth.envelope import decay_envelope


def make_kick(sample_rate: int) -> numpy.ndarray:
    sample_count = int(0.45 * sample_rate)
    times = numpy.arange(sample_count) / sample_rate
    frequency = 45.0 + 105.0 * numpy.exp(-times / 0.035)
    phase = 2 * numpy.pi * numpy.cumsum(frequency) / sample_rate
    body = numpy.sin(phase) * decay_envelope(sample_count, sample_rate, 0.16)
    click = numpy.random.default_rng(1).uniform(-1, 1, sample_count) * decay_envelope(sample_count, sample_rate, 0.004)
    return body + 0.25 * click
