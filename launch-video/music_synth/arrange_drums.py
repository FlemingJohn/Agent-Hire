import numpy

from music_synth.instruments.clap import make_clap
from music_synth.instruments.hihat import make_hihat
from music_synth.instruments.kick import make_kick
from music_synth.mixer import place_sound
from music_synth.song_plan import SongPlan
from music_synth.song_timing import bar_energy, eighth_times, section_for_bar


def arrange_drums(plan: SongPlan, track: numpy.ndarray) -> None:
    kick = make_kick(plan.sample_rate)
    clap = make_clap(plan.sample_rate)
    hihat = make_hihat(plan.sample_rate)
    for bar in range(plan.bar_count):
        section = section_for_bar(plan, bar)
        times = eighth_times(plan, bar)
        bars_into_section = bar - section.first_bar
        loudness = bar_energy(plan, bar)
        for index, time in enumerate(times):
            is_on_beat = index % 2 == 0
            beat_number = index // 2
            if section.kick and is_on_beat:
                half_time = section.name.endswith("build") and bars_into_section < 2
                if not half_time or beat_number % 2 == 0:
                    place_sound(track, kick, time, 0.35 + 0.6 * loudness, plan.sample_rate)
            if section.clap and is_on_beat and beat_number % 2 == 1:
                place_sound(track, clap, time, 0.15 + 0.3 * loudness, plan.sample_rate)
            if section.hats and not is_on_beat:
                place_sound(track, hihat, time, 0.1 + 0.22 * loudness, plan.sample_rate)
            if section.hats and is_on_beat and section.energy >= 0.95:
                place_sound(track, hihat, time, 0.1, plan.sample_rate)
