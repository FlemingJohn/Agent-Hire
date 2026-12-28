import numpy

from music_synth.envelope import decay_envelope
from music_synth.filters import band_pass


def make_clap(sample_rate: int) -> numpy.ndarray:
    sample_count = int(0.3 * sample_rate)
    noise = numpy.random.default_rng(2).uniform(-1, 1, sample_count)
    shaped = band_pass(noise, sample_rate, 900.0, 3200.0)
    envelope = decay_envelope(sample_count, sample_rate, 0.07)
    flutter = numpy.ones(sample_count)
    burst_gap = int(0.011 * sample_rate)
    for burst in range(3):
        start = burst * burst_gap
        flutter[start:start + burst_gap // 2] = 1.6
    return shaped * envelope * flutter
