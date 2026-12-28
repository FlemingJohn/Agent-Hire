import sys
from pathlib import Path

from music_analysis.build_beat_map import build_beat_map

music_path = sys.argv[1]
output_path = sys.argv[2]
beat_map = build_beat_map(music_path)
Path(output_path).write_text(beat_map.model_dump_json(by_alias=True, indent=2))
print(f"Saved {output_path}: {len(beat_map.beat_times)} beats, {len(beat_map.downbeat_times)} bars, {beat_map.tempo} bpm")
