import type { BeatMap } from "@/shared/types/beatMap";

export function findWordStartFrames(
  beatMap: BeatMap,
  startFrame: number,
  endFrame: number,
  fps: number,
): number[] {
  const wordStartFrames: number[] = [];
  for (const downbeatTime of beatMap.downbeatTimes) {
    const downbeatFrame = Math.round(downbeatTime * fps);
    if (downbeatFrame >= startFrame && downbeatFrame < endFrame) {
      wordStartFrames.push(downbeatFrame - startFrame);
    }
  }
  return wordStartFrames;
}
