import sys

from music_synth.build_song import SAMPLE_RATE, build_song
from music_synth.write_audio import write_audio

beat_map_path = sys.argv[1]
output_path = sys.argv[2]
song = build_song(beat_map_path)
write_audio(song, output_path, SAMPLE_RATE)
print(f"Saved {output_path}: {len(song) / SAMPLE_RATE:.1f} seconds")
