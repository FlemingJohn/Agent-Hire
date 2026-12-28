"use client";

import { useMemo } from "react";
import { restoreConnections } from "@/lib/diagram/restoreConnections";
import { restoreItems } from "@/lib/diagram/restoreItems";
import type { DiagramFile } from "@/types/diagram/DiagramFile";

export function useSteadyDrawing(file: DiagramFile) {
  const savedFile = JSON.stringify(file);

  return useMemo(() => {
    const drawing: DiagramFile = JSON.parse(savedFile);
    return { nodes: restoreItems(drawing), edges: restoreConnections(drawing) };
  }, [savedFile]);
}
