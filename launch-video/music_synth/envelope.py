import numpy


def decay_envelope(sample_count: int, sample_rate: int, decay_seconds: float) -> numpy.ndarray:
    times = numpy.arange(sample_count) / sample_rate
    return numpy.exp(-times / decay_seconds)


def attack_release_envelope(sample_count: int, sample_rate: int, attack_seconds: float, release_seconds: float) -> numpy.ndarray:
    envelope = numpy.ones(sample_count)
    attack_samples = min(sample_count, int(attack_seconds * sample_rate))
    release_samples = min(sample_count, int(release_seconds * sample_rate))
    if attack_samples > 0:
        envelope[:attack_samples] = numpy.linspace(0.0, 1.0, attack_samples)
    if release_samples > 0:
        envelope[sample_count - release_samples:] *= numpy.linspace(1.0, 0.0, release_samples)
    return envelope
