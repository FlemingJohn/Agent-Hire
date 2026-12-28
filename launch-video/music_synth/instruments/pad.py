import numpy
from scipy.signal import sawtooth

from music_synth.envelope import attack_release_envelope
from music_synth.filters import low_pass

DETUNE_AMOUNTS = [-0.004, 0.0, 0.004]


def make_pad_chord(frequencies: list[float], length_in_seconds: float, sample_rate: int, brightness: float) -> numpy.ndarray:
    sample_count = int(length_in_seconds * sample_rate)
    times = numpy.arange(sample_count) / sample_rate
    tone = numpy.zeros(sample_count)
    for frequency in frequencies:
        for detune in DETUNE_AMOUNTS:
            tone += sawtooth(2 * numpy.pi * frequency * (1 + detune) * times)
    tone = tone / (len(frequencies) * len(DETUNE_AMOUNTS))
    filtered = low_pass(tone, sample_rate, 700.0 + 2200.0 * brightness)
    return filtered * attack_release_envelope(sample_count, sample_rate, 0.35, 0.45)
