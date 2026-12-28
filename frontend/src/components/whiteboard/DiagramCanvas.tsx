"use client";

import { Background, BackgroundVariant, ConnectionMode, ReactFlow, ReactFlowProvider, ViewportPortal } from "@xyflow/react";
import "@xyflow/react/dist/base.css";
import { BoardConnectionLine } from "@/components/whiteboard/BoardConnectionLine";
import { BoardItemCard } from "@/components/whiteboard/BoardItemCard";
import { ConnectionMarkers } from "@/components/whiteboard/ConnectionMarkers";
import { useSteadyDrawing } from "@/hooks/useSteadyDrawing";
import type { DiagramCanvasProps } from "@/types/components/DiagramCanvasProps";

const itemTypes = { item: BoardItemCard };
const connectionTypes = { line: BoardConnectionLine };
const fitting = { padding: 0.18 };
const hiddenCredit = { hideAttribution: true };

export function DiagramCanvas({ file }: DiagramCanvasProps) {
  const { nodes, edges } = useSteadyDrawing(file);

  return (
    <ReactFlowProvider>
      <ReactFlow
        nodes={nodes}
        edges={edges}
        nodeTypes={itemTypes}
        edgeTypes={connectionTypes}
        connectionMode={ConnectionMode.Loose}
        nodesDraggable={false}
        nodesConnectable={false}
        elementsSelectable={false}
        zoomOnScroll={false}
        fitView
        fitViewOptions={fitting}
        proOptions={hiddenCredit}
      >
        <Background variant={BackgroundVariant.Dots} gap={16} size={1} />
        <ViewportPortal>
          <ConnectionMarkers />
        </ViewportPortal>
      </ReactFlow>
    </ReactFlowProvider>
  );
}
