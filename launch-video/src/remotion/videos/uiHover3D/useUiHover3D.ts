import { interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";

export function useUiHover3D() {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const slideIn = spring({
    frame,
    fps,
    config: { damping: 20, stiffness: 80 },
  });

  const tiltProgress = interpolate(frame, [34, 78], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const smoothTilt = 1 - Math.pow(1 - tiltProgress, 3);

  const settlePan = interpolate(frame, [170, 210], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  const panY =
    interpolate(slideIn, [0, 1], [-120, 0]) +
    interpolate(settlePan, [0, 1], [0, 28]);
  const panX =
    interpolate(smoothTilt, [0, 1], [0, -34]) +
    interpolate(settlePan, [0, 1], [0, 46]);

  const zoom =
    interpolate(slideIn, [0, 1], [0.98, 1]) +
    interpolate(smoothTilt, [0, 1], [0, 0.08]);

  const tiltX = interpolate(smoothTilt, [0, 1], [0, 12]);
  const tiltY = interpolate(smoothTilt, [0, 1], [0, 18]);
  const tiltZ = interpolate(smoothTilt, [0, 1], [0, -1.8]);

  const liftUp = interpolate(frame, [62, 84], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const liftDown = interpolate(frame, [150, 172], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const smoothUp = 1 - Math.pow(1 - liftUp, 3);
  const smoothDown = liftDown * liftDown * (3 - 2 * liftDown);
  const screenLift = Math.max(0, smoothUp - smoothDown);

  return {
    panX,
    panY,
    zoom,
    tiltX,
    tiltY,
    tiltZ,
    screenLift,
  };
}
