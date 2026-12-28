import numpy

from music_synth.chords import chord_for_bar
from music_synth.instruments.lead import make_lead_note
from music_synth.mixer import place_sound
from music_synth.notes import note_frequency
from music_synth.song_plan import SongPlan
from music_synth.song_timing import eighth_times, section_for_bar

FIRST_PHRASE = [2, -1, 1, 2, -1, 0, 1, -1]
SECOND_PHRASE = [0, -1, 1, 0, 2, -1, 1, -1]


def arrange_lead(plan: SongPlan, track: numpy.ndarray) -> None:
    for bar in range(plan.bar_count):
        section = section_for_bar(plan, bar)
        if not section.lead:
            continue
        notes = chord_for_bar(bar).notes
        phrase = FIRST_PHRASE
        if (bar - section.first_bar) % 2 == 1:
            phrase = SECOND_PHRASE
        times = eighth_times(plan, bar)
        for index, time in enumerate(times):
            step = phrase[index % len(phrase)]
            if step < 0:
                continue
            if index + 1 < len(times):
                length = times[index + 1] - time
            else:
                length = times[index] - times[index - 1]
            frequency = note_frequency(notes[step], 5)
            place_sound(track, make_lead_note(frequency, length * 1.6, plan.sample_rate), time, 0.2, plan.sample_rate)
