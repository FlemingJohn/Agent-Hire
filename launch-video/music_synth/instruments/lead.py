import numpy
from scipy.signal import sawtooth, square

from music_synth.envelope import attack_release_envelope, decay_envelope
from music_synth.filters import low_pass


def make_lead_note(frequency: float, length_in_seconds: float, sample_rate: int) -> numpy.ndarray:
    sample_count = int(length_in_seconds * sample_rate)
    times = numpy.arange(sample_count) / sample_rate
    tone = 0.5 * square(2 * numpy.pi * frequency * times) + 0.5 * sawtooth(2 * numpy.pi * frequency * 1.003 * times)
    filtered = low_pass(tone, sample_rate, 3200.0)
    shape = 0.55 + 0.45 * decay_envelope(sample_count, sample_rate, 0.12)
    return filtered * shape * attack_release_envelope(sample_count, sample_rate, 0.004, 0.03)
