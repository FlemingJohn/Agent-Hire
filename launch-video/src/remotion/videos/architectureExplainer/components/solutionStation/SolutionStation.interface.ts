import type { SolutionStep } from "@/shared/types/project";

export interface SolutionStationProps {
  step: SolutionStep;
  number: number;
  centerX: number;
  reachedFrame: number;
}
