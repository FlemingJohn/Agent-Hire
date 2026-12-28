import numpy

from music_synth.chords import chord_for_bar
from music_synth.instruments.impact import make_impact
from music_synth.instruments.pad import make_pad_chord
from music_synth.instruments.riser import make_riser
from music_synth.mixer import place_sound
from music_synth.notes import note_frequency
from music_synth.song_plan import SongPlan
from music_synth.song_timing import bar_length, bar_start


def arrange_effects(plan: SongPlan, track: numpy.ndarray) -> None:
    impact = make_impact(plan.sample_rate)
    first_downbeat = bar_start(plan, 0)
    swell_notes = []
    for note in chord_for_bar(0).notes:
        swell_notes.append(note_frequency(note, 3))
    swell = make_pad_chord(swell_notes, first_downbeat + 0.4, plan.sample_rate, 0.1)
    place_sound(track, swell, 0.0, 0.35, plan.sample_rate)
    for index, section in enumerate(plan.sections):
        if section.energy >= 0.95 or section.name == "outro":
            place_sound(track, impact, bar_start(plan, section.first_bar), 0.55, plan.sample_rate)
        if section.riser_into_next and index + 1 < len(plan.sections):
            last_bar = section.last_bar
            riser = make_riser(bar_length(plan, last_bar), plan.sample_rate)
            place_sound(track, riser, bar_start(plan, last_bar), 0.3, plan.sample_rate)
