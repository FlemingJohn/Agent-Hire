import type { ArchitectureLayer, Brand, SolutionStep } from "@/shared/types/project";

export interface ArchitectureExplainerProps {
  brand: Brand;
  label: string;
  title: string;
  steps: SolutionStep[];
  layers: ArchitectureLayer[];
  stopLabel: string;
}
