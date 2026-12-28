import type { ArchitectureComponent } from "@/shared/types/project";

export interface ComponentRowProps {
  component: ArchitectureComponent;
  delayFrames: number;
  activeStepNumber: number;
}
