import type { Position } from "@xyflow/react";
import type { DiagramConnectionData } from "@/types/diagram/DiagramConnectionData";

export type ConnectionLabelsProps = {
  data: DiagramConnectionData;
  route: {
    sourceX: number;
    sourceY: number;
    targetX: number;
    targetY: number;
    sourcePosition: Position;
    targetPosition: Position;
  };
  middleX: number;
  middleY: number;
};
