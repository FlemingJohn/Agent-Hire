import type { TimelineTransition } from "@/shared/types/timeline";

export function chooseTransition(
  energyBefore: number,
  energyAfter: number,
): TimelineTransition {
  const energyJump = energyAfter - energyBefore;
  if (energyAfter >= 0.85 || energyJump >= 0.25) {
    return { kind: "punch", durationInFrames: 8 };
  }
  if (energyAfter < 0.45) {
    return { kind: "soft", durationInFrames: 24 };
  }
  return { kind: "sweep", durationInFrames: 14 };
}
