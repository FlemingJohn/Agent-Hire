import numpy


def sidechain_pump(music: numpy.ndarray, kick_track: numpy.ndarray, sample_rate: int) -> numpy.ndarray:
    window = int(0.01 * sample_rate)
    loudness = numpy.convolve(numpy.abs(kick_track), numpy.ones(window) / window, mode="same")
    duck = 1.0 - 0.55 * numpy.clip(loudness / max(loudness.max(), 1e-9) * 2.5, 0.0, 1.0)
    return music * duck


def master_mix(tracks: list[numpy.ndarray], sample_rate: int, fade_seconds: float) -> numpy.ndarray:
    mix = numpy.zeros(len(tracks[0]))
    for track in tracks:
        mix += track
    mix = numpy.tanh(mix * 1.2)
    fade_samples = int(fade_seconds * sample_rate)
    mix[len(mix) - fade_samples:] *= numpy.linspace(1.0, 0.0, fade_samples)
    peak = numpy.abs(mix).max()
    return mix / peak * 0.89
