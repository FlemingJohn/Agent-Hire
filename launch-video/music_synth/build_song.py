import json
from pathlib import Path

import numpy

from music_synth.arrange_bass import arrange_bass
from music_synth.arrange_drums import arrange_drums
from music_synth.arrange_effects import arrange_effects
from music_synth.arrange_harmony import arrange_harmony
from music_synth.arrange_lead import arrange_lead
from music_synth.beat_grid import extend_beat_times
from music_synth.master import master_mix, sidechain_pump
from music_synth.plan_sections import plan_sections
from music_synth.song_plan import SongPlan

SAMPLE_RATE = 44100


def read_song_plan(beat_map_path: str) -> SongPlan:
    beat_map = json.loads(Path(beat_map_path).read_text())
    beat_times = extend_beat_times(beat_map["beatTimes"], beat_map["durationInSeconds"], beat_map["tempo"])
    return SongPlan(
        sample_rate=SAMPLE_RATE,
        duration_in_seconds=beat_map["durationInSeconds"],
        beat_times=beat_times,
        bar_count=len(beat_times) // 4,
        sections=plan_sections(),
    )


def build_song(beat_map_path: str) -> numpy.ndarray:
    plan = read_song_plan(beat_map_path)
    sample_count = int(plan.duration_in_seconds * SAMPLE_RATE)
    drums = numpy.zeros(sample_count)
    bass = numpy.zeros(sample_count)
    harmony = numpy.zeros(sample_count)
    lead = numpy.zeros(sample_count)
    effects = numpy.zeros(sample_count)
    arrange_drums(plan, drums)
    arrange_bass(plan, bass)
    arrange_harmony(plan, harmony)
    arrange_lead(plan, lead)
    arrange_effects(plan, effects)
    pumped_bass = sidechain_pump(bass, drums, SAMPLE_RATE)
    pumped_harmony = sidechain_pump(harmony, drums, SAMPLE_RATE)
    return master_mix([drums, pumped_bass, pumped_harmony, lead, effects], SAMPLE_RATE, 4.0)
