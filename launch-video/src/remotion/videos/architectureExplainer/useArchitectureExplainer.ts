import { interpolate, useCurrentFrame } from "remotion";
import { useEnterProgress } from "@/shared/hooks/useEnterProgress";
import { findCurrentStep, stationCenterX, stepReachedFrame } from "./stationLayout";

const STOP_FRAME_AFTER_LAST_STEP = 30;

export function panelDelay(index: number): number {
  return 12 + index * 8;
}

export function componentDelay(layerIndex: number, componentIndex: number): number {
  return 20 + layerIndex * 8 + componentIndex * 4;
}

export function useArchitectureExplainer(stepCount: number) {
  const frame = useCurrentFrame();
  const header = useEnterProgress(0);
  const lastStepFrame = stepReachedFrame(stepCount - 1);
  const stop = useEnterProgress(lastStepFrame + STOP_FRAME_AFTER_LAST_STEP);

  const tokenX = interpolate(
    frame,
    [stepReachedFrame(0), lastStepFrame],
    [stationCenterX(0, stepCount), stationCenterX(stepCount - 1, stepCount)],
    { extrapolateLeft: "clamp", extrapolateRight: "clamp" },
  );

  const currentStep = findCurrentStep(frame, stepCount);
  const isFlowFinished = frame >= lastStepFrame + STOP_FRAME_AFTER_LAST_STEP;

  return { frame, header, stop, tokenX, currentStep, isFlowFinished };
}
