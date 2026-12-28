import { interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";

export function useEnterProgress(delayFrames: number) {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const progress = spring({
    frame: frame - delayFrames,
    fps,
    config: { damping: 18, stiffness: 120 },
  });
  return {
    opacity: progress,
    offsetY: interpolate(progress, [0, 1], [28, 0]),
    progress,
  };
}
