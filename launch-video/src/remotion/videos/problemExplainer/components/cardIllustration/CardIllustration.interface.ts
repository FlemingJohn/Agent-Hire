import type { ProblemCard } from "@/shared/types/project";

export interface CardIllustrationProps {
  kind: ProblemCard["illustration"];
  delayFrames: number;
}

export interface DrawingProps {
  delayFrames: number;
}
