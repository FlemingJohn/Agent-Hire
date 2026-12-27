import { classLineLooks } from "@/lib/diagram/classLineLooks";
import { tableEndMarkers } from "@/lib/diagram/tableEndMarkers";
import type { ConnectionLook } from "@/types/diagram/ConnectionLook";
import type { DiagramConnectionData } from "@/types/diagram/DiagramConnectionData";

export function getConnectionLook(data: DiagramConnectionData): ConnectionLook {
  if (data.kind === "er") return { startMarker: tableEndMarkers[data.startEnd], endMarker: tableEndMarkers[data.endEnd], isDashed: false };
  return classLineLooks[data.classLineType];
}
