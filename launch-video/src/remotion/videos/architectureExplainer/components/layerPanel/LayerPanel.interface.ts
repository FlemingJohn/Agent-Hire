import type { ArchitectureLayer } from "@/shared/types/project";

export interface LayerPanelProps {
  layer: ArchitectureLayer;
  layerIndex: number;
  left: number;
  width: number;
  delayFrames: number;
  activeComponentIndex: number;
  activeStepNumber: number;
}
