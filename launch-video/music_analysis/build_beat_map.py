import librosa

from music_analysis.beat_map import BeatMap
from music_analysis.find_beats import find_beats
from music_analysis.find_downbeat_phase import find_downbeat_phase
from music_analysis.load_music import load_music
from music_analysis.measure_energy import measure_energy


def build_beat_map(path: str) -> BeatMap:
    samples, sample_rate = load_music(path)
    tempo, beat_frames = find_beats(samples, sample_rate)
    onset_strength = librosa.onset.onset_strength(y=samples, sr=sample_rate)
    loudness = librosa.feature.rms(y=samples)[0]
    phase = find_downbeat_phase(beat_frames, onset_strength)
    downbeat_frames = beat_frames[phase::4]
    beat_times = librosa.frames_to_time(beat_frames, sr=sample_rate)
    downbeat_times = librosa.frames_to_time(downbeat_frames, sr=sample_rate)
    rounded_beat_times = []
    for time in beat_times:
        rounded_beat_times.append(round(float(time), 3))
    rounded_downbeat_times = []
    for time in downbeat_times:
        rounded_downbeat_times.append(round(float(time), 3))
    return BeatMap(
        duration_in_seconds=round(len(samples) / sample_rate, 3),
        tempo=round(tempo, 2),
        beat_times=rounded_beat_times,
        beat_energy=measure_energy(list(beat_frames), loudness),
        downbeat_times=rounded_downbeat_times,
        bar_energy=measure_energy(list(downbeat_frames), loudness),
    )
