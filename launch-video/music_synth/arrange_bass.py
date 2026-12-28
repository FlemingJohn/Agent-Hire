import numpy

from music_synth.chords import chord_for_bar
from music_synth.instruments.bass import make_bass_note
from music_synth.mixer import place_sound
from music_synth.notes import note_frequency
from music_synth.song_plan import SongPlan
from music_synth.song_timing import bar_energy, eighth_times, section_for_bar


def arrange_bass(plan: SongPlan, track: numpy.ndarray) -> None:
    for bar in range(plan.bar_count):
        section = section_for_bar(plan, bar)
        if not section.bass:
            continue
        root = note_frequency(chord_for_bar(bar).root, 2)
        loudness = bar_energy(plan, bar)
        times = eighth_times(plan, bar)
        for index, time in enumerate(times):
            is_off_beat = index % 2 == 1
            if index + 1 < len(times):
                length = times[index + 1] - time
            else:
                length = times[index] - times[index - 1]
            if is_off_beat:
                place_sound(track, make_bass_note(root, length * 0.9, plan.sample_rate), time, 0.2 + 0.4 * loudness, plan.sample_rate)
            elif section.energy >= 0.95:
                place_sound(track, make_bass_note(root * 2, length * 0.6, plan.sample_rate), time, 0.3, plan.sample_rate)
