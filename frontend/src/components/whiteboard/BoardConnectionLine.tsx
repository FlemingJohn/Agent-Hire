import { BaseEdge, getSmoothStepPath, useInternalNode } from "@xyflow/react";
import { ConnectionLabels } from "@/components/whiteboard/ConnectionLabels";
import { defaultConnectionData } from "@/lib/diagram/defaultConnectionData";
import { getConnectionLook } from "@/lib/diagram/getConnectionLook";
import { getConnectionRoute } from "@/lib/diagram/getConnectionRoute";
import { getItemRectangle } from "@/lib/diagram/getItemRectangle";
import { getMarkerUrl } from "@/lib/diagram/getMarkerUrl";
import styles from "@/styles/whiteboard/ConnectionLine.module.css";
import type { BoardConnectionLineProps } from "@/types/components/BoardConnectionLineProps";

export function BoardConnectionLine({ id, source, target, data }: BoardConnectionLineProps) {
  const sourceItem = useInternalNode(source);
  const targetItem = useInternalNode(target);
  if (!sourceItem || !targetItem) return null;

  const lineData = data ?? { ...defaultConnectionData, kind: "class" as const };
  const look = getConnectionLook(lineData);
  const route = getConnectionRoute(getItemRectangle(sourceItem), getItemRectangle(targetItem));
  const [path, middleX, middleY] = getSmoothStepPath({ ...route, borderRadius: 8 });

  return (
    <>
      <BaseEdge
        id={id}
        path={path}
        className={look.isDashed ? styles.dashed : undefined}
        markerStart={getMarkerUrl(look.startMarker)}
        markerEnd={getMarkerUrl(look.endMarker)}
      />
      <ConnectionLabels data={lineData} route={route} middleX={middleX} middleY={middleY} />
    </>
  );
}
