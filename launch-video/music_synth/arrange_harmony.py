import numpy

from music_synth.chords import chord_for_bar
from music_synth.instruments.pad import make_pad_chord
from music_synth.instruments.pluck import make_pluck
from music_synth.mixer import place_sound
from music_synth.notes import note_frequency
from music_synth.song_plan import SongPlan
from music_synth.song_timing import bar_length, bar_start, eighth_times, section_for_bar

ARPEGGIO_STEPS = [0, 1, 2, 1, 0, 1, 2, 1]


def chord_frequencies(bar: int, octave: int) -> list[float]:
    frequencies = []
    for note in chord_for_bar(bar).notes:
        frequencies.append(note_frequency(note, octave))
    return frequencies


def arrange_harmony(plan: SongPlan, track: numpy.ndarray) -> None:
    for bar in range(plan.bar_count):
        section = section_for_bar(plan, bar)
        start = bar_start(plan, bar)
        length = bar_length(plan, bar)
        if section.name == "outro":
            if bar == section.first_bar:
                outro_length = plan.duration_in_seconds - start
                pad = make_pad_chord(chord_frequencies(0, 3), outro_length, plan.sample_rate, 0.2)
                place_sound(track, pad, start, 0.5, plan.sample_rate)
            continue
        if section.pad:
            pad = make_pad_chord(chord_frequencies(bar, 3), length + 0.3, plan.sample_rate, section.energy)
            place_sound(track, pad, start, 0.32 + 0.12 * (1 - section.energy), plan.sample_rate)
        if section.arpeggio:
            octave = 5 if section.energy >= 0.5 else 4
            notes = chord_frequencies(bar, octave)
            for index, time in enumerate(eighth_times(plan, bar)):
                frequency = notes[ARPEGGIO_STEPS[index % len(ARPEGGIO_STEPS)]]
                place_sound(track, make_pluck(frequency, plan.sample_rate), time, 0.16 + 0.08 * section.energy, plan.sample_rate)
