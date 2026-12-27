import type { Edge } from "@xyflow/react";
import type { DiagramConnectionData } from "@/types/diagram/DiagramConnectionData";

export type DiagramConnection = Edge<DiagramConnectionData, "line">;
