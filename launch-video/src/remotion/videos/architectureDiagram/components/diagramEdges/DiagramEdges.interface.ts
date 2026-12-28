import type { DiagramEdge, DiagramPoint } from "@/shared/types/project";

export interface DiagramEdgesProps {
  edges: DiagramEdge[];
  pulsePath: DiagramPoint[];
}

export interface EdgeLineProps {
  edge: DiagramEdge;
}
