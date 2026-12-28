import type { Brand, DiagramEdge, DiagramGroup, DiagramNode, DiagramPoint } from "@/shared/types/project";

export interface ArchitectureDiagramProps {
  brand: Brand;
  label: string;
  title: string;
  groups: DiagramGroup[];
  nodes: DiagramNode[];
  edges: DiagramEdge[];
  pulsePath: DiagramPoint[];
}
