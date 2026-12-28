import { interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import type { BeatMap } from "@/shared/types/beatMap";

const PULSE_FADE_SECONDS = 0.22;
const QUIET_PULSE = 0.004;
const LOUD_PULSE_EXTRA = 0.012;
const DOWNBEAT_BOOST = 1.5;
const DROP_ENERGY = 0.85;

function findLatestBeat(beatTimes: number[], second: number): number {
  let latestBeat = -1;
  for (let index = 0; index < beatTimes.length; index += 1) {
    if (beatTimes[index] <= second) {
      latestBeat = index;
    }
  }
  return latestBeat;
}

function isDownbeat(beatMap: BeatMap, beatTime: number): boolean {
  for (const downbeatTime of beatMap.downbeatTimes) {
    if (downbeatTime === beatTime) {
      return true;
    }
  }
  return false;
}

export function useBeatPulse(beatMap: BeatMap, sceneStartFrame: number) {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const second = (sceneStartFrame + frame) / fps;
  const latestBeat = findLatestBeat(beatMap.beatTimes, second);
  if (latestBeat < 0) {
    return { pulseScale: 1 };
  }
  if (beatMap.beatEnergy[latestBeat] < DROP_ENERGY) {
    return { pulseScale: 1 };
  }
  const beatTime = beatMap.beatTimes[latestBeat];
  const fade = interpolate(second - beatTime, [0, PULSE_FADE_SECONDS], [1, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  let strength = QUIET_PULSE + LOUD_PULSE_EXTRA * beatMap.beatEnergy[latestBeat];
  if (isDownbeat(beatMap, beatTime)) {
    strength = strength * DOWNBEAT_BOOST;
  }
  return { pulseScale: 1 + fade * strength };
}
