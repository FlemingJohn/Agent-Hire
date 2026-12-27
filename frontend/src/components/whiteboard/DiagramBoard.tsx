"use client";

import { Background, BackgroundVariant, ConnectionMode, ReactFlow, ReactFlowProvider, ViewportPortal } from "@xyflow/react";
import "@xyflow/react/dist/base.css";
import { BoardConnectionLine } from "@/components/whiteboard/BoardConnectionLine";
import { BoardItemCard } from "@/components/whiteboard/BoardItemCard";
import { ConnectionMarkers } from "@/components/whiteboard/ConnectionMarkers";
import { restoreConnections } from "@/lib/diagram/restoreConnections";
import { restoreItems } from "@/lib/diagram/restoreItems";
import styles from "@/styles/whiteboard/DiagramBoard.module.css";
import type { DiagramBoardProps } from "@/types/components/DiagramBoardProps";

const itemTypes = { item: BoardItemCard };
const connectionTypes = { line: BoardConnectionLine };

export function DiagramBoard({ diagram, waitingText, isLarge = false }: DiagramBoardProps) {
  if (!diagram) return <div className={isLarge ? styles.largeEmpty : styles.empty}>{waitingText}</div>;

  return (
    <div className={isLarge ? styles.largeFrame : undefined}>
      <div className={isLarge ? styles.largeBoard : styles.board}>
        <ReactFlowProvider>
          <ReactFlow
            key={`${diagram.view}-${diagram.file.items.length}-${diagram.checked_by}`}
            nodes={restoreItems(diagram.file)}
            edges={restoreConnections(diagram.file)}
            nodeTypes={itemTypes}
            edgeTypes={connectionTypes}
            connectionMode={ConnectionMode.Loose}
            nodesDraggable={false}
            nodesConnectable={false}
            elementsSelectable={false}
            zoomOnScroll={false}
            fitView
            fitViewOptions={{ padding: 0.18 }}
            proOptions={{ hideAttribution: true }}
          >
            <Background variant={BackgroundVariant.Dots} gap={16} size={1} />
            <ViewportPortal>
              <ConnectionMarkers />
            </ViewportPortal>
          </ReactFlow>
        </ReactFlowProvider>
      </div>
      <p className={styles.caption}>
        Drawn by {diagram.drawn_by}
        {diagram.checked_by ? `, checked by ${diagram.checked_by}` : ", waiting for Atlas to check"} · Boxline diagram file
      </p>
    </div>
  );
}
