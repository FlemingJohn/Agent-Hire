import numpy

from music_synth.envelope import decay_envelope


def make_pluck(frequency: float, sample_rate: int) -> numpy.ndarray:
    sample_count = int(0.35 * sample_rate)
    times = numpy.arange(sample_count) / sample_rate
    tone = numpy.sin(2 * numpy.pi * frequency * times) + 0.35 * numpy.sin(4 * numpy.pi * frequency * times)
    return tone * decay_envelope(sample_count, sample_rate, 0.11)
