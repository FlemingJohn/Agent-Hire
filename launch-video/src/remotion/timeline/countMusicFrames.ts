import type { BeatMap } from "@/shared/types/beatMap";

export function countMusicFrames(beatMap: BeatMap, fps: number): number {
  return Math.round(beatMap.durationInSeconds * fps);
}
