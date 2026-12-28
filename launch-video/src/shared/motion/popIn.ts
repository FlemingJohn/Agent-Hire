import { spring } from "remotion";

export function popIn(frame: number, fps: number, delayFrames: number): number {
  return spring({
    frame: frame - delayFrames,
    fps,
    config: { damping: 14, stiffness: 140 },
  });
}
